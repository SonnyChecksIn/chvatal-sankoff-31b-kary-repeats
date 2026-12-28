// Standalone exact verifier. Input is a little-endian vector, in BFS state order.
// Computes absolute LCS boundaries, with -1 sentinels for discarded letters.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <stdexcept>
#include <vector>
using namespace std;
using wide=__int128_t;
using key=__uint128_t;
using u64=uint64_t;
static void ensure(bool b){if(!b)throw runtime_error("invalid certificate");}
string dec(wide n){ if(n<0)return "-"+dec(-n);if(n<10)return string(1,'0'+int(n));return dec(n/10)+char('0'+n%10); }
constexpr int MAXH=7;
int k,HX,HY,all;
struct Arm{
 int h=0;
 Arm(int len):h(len){}
 int w[MAXH]={}, a[MAXH+1]={};
 int block()const{
  int ret=0;
  for(int i=0;i<h;++i)if(a[i]==a[h]){ensure(w[i]>=0);ret|=1<<w[i];}
  return ret;
 }
 Arm extend(int c)const{
  Arm r=*this;
  for(int i=0;i<h;++i)r.a[i+1]=w[i]==c?a[i]+1:max(a[i+1],r.a[i]);
  return r;
 }
 void shift(int c,int n){
  for(int i=0;i<h-1;++i)w[i]=w[i+1];
  w[h-1]=c;
  for(int i=0;i<h;++i)a[i]=a[i+1];
  a[h]=n;
 }
};
struct Node{Arm X{HX},Y{HY};int V=0,U=0;};
key encode(Node s){
 // For k=4 lower the oldest X value by one if its next two increments are 01.
 if(k==4 && s.X.a[2]>s.X.a[1]) s.X.a[0]=s.X.a[1]-1;
 int col=s.X.block();
 s.V|=s.Y.block();
 if(s.U)s.U|=col|s.V;
 if((s.U|s.V|col)==all)return 0;
 int id[16];fill_n(id,16,-1);int cnt=0;
 key code=1;
 for(auto &x:{s.X,s.Y}){
  int h=x.h;bool live=false;
  for(int j=0;j<h;++j){
   int bit=x.a[j+1]-x.a[j];
   ensure(bit==0||bit==1);
   if(!bit||j>=h-2)live=true;
   int symbol=15;
   if(live){
    int a=x.w[j]; ensure(0<=a&&a<k);
    if(id[a]<0)id[a]=cnt++;
    symbol=id[a];
   }
   code=32*code+2*symbol+bit;
  }
 }
 for(int mask:{s.V,s.U}){
  int m=0;
  for(int a=0;a<k;++a)if(mask&(1<<a)){
   if(id[a]<0)id[a]=cnt++;
   m|=1<<id[a];
  }
  code=(code<<k)+m;
 }
 return code;
}
Node decode(key b){
 Node s;
 s.U=int(b&all);b>>=k;s.V=int(b&all);b>>=k;
 for(Arm* t:{&s.Y,&s.X}){
  int h=t->h;for(int i=h-1;i>=0;--i){
   int val=int(b&31);b>>=5;
   t->a[i]=t->a[i+1]-(val%2);
   t->w[i]=val/2==15?-1:val/2;
  }
 }
 ensure(b==1);return s;
}
struct Index{
 vector<key> states;vector<uint32_t> slots;
 Index(size_t n){
  size_t p=2;while(7*p<10*n)p*=2;
  slots.resize(p);states.reserve(n);
 }
 size_t insert(key b){
  u64 t=u64(b)^((u64(b>>64))*0x9e3779b97f4a7c15ULL);
  t=(t^(t>>33))*0xff51afd7ed558ccdULL;
  t=(t^(t>>33))*0xc4ceb9fe1a85ec53ULL;
  t^=t>>33;
  size_t i=t&(slots.size()-1);
  while(slots[i]){
   if(states[slots[i]-1]==b)return slots[i]-1;
   i=(i+1)&(slots.size()-1);
  }
  ensure(states.size()<states.capacity());
  states.push_back(b);slots[i]=states.size();return slots[i]-1;
 }
};
int main(int argc,char **argv){
 try{
  ensure(argc==9);
  k=stoi(argv[1]); HX=stoi(argv[2]); HY=stoi(argv[3]);
  ensure(k>=3&&k<=12&&HX>=3&&HX<=MAXH&&HY>=3&&HY<=MAXH);
  all=(1<<k)-1;
  long long z=stoll(argv[4]),T=stoll(argv[5]),U=stoll(argv[6]),L=stoll(argv[7]);
  constexpr long long Q=100000,B=1000000000,scale=100000000;
  ensure(z>0&&k*wide(z)<Q&&L>0&&L<=300000000&&T>=100&&T<=130&&U>=100&&U<=130);
  ensure(z*((k-1)*10000+T*U)<=Q*10000);
  ifstream f(argv[8],ios::binary|ios::ate);
  auto bytes=f.tellg();ensure(bytes>0&&bytes%4==0&&bytes<=400000000);
  size_t n=bytes/4;f.seekg(0);vector<uint32_t> v(n);
  for(auto &x:v){
   unsigned char raw[4];ensure(bool(f.read((char*)raw,4)));
   x=0;for(int j=3;j>=0;--j)x=x*256+raw[j];
   ensure(x>0&&x<=1000000000);
  }
  Index index(n);
  Node root;
  for(int j=0;j<=HX;++j)root.X.a[j]=j-HX;
  for(int j=0;j<=HY;++j)root.Y.a[j]=j-HY;
  auto weight=[&](const Arm& a,int c){
   return (a.w[a.h-1]==c ? T:100)*(a.w[a.h-2]==c ? U:100);
  };
  index.insert(encode(root));
  u64 skips=0,matches=0;
  wide minslack=wide(1)<<125;
  for(size_t i=0;i<index.states.size();++i){
   Node s=decode(index.states[i]);
   wide A=0,M=0;
   auto include=[&](Node &t,bool match,long long factor){
    key b=encode(t);if(!b)return;
    size_t j=index.insert(b);ensure(j<n);
    (match?M:A)+=wide(v[j])*factor;
    ++(match?matches:skips);
   };
   int cf=s.X.block();
   for(int c=0;c<k;++c){
    Node t=s;int b=1<<c;
    t.Y=s.Y.extend(c);
    if(!(s.V&b)&&t.Y.a[HY]==0){
     t.X.shift(c,0);t.U|=cf|b;include(t,false,10000*weight(s.X,c));
    }
    if(!s.U){
     t=s;t.X=s.X.extend(c);
     if(t.X.a[HX]==0&&t.X.a[HX-1]<0){
      t.Y.shift(c,0);t.V|=b;include(t,false,10000*weight(s.Y,c));
     }
    }
   }
   for(int c=0;c<k;++c){
    Node t;t.X=s.X.extend(c);t.Y=s.Y.extend(c);
    if(((s.V|s.U|cf)&(1<<c))||t.X.a[HX]!=0||t.Y.a[HY]!=0)continue;
    t.X.shift(c,1);t.Y.shift(c,1);include(t,true,weight(s.X,c)*weight(s.Y,c));
   }
   wide residual=wide(Q)*Q*L*v[i]*scale-wide(z)*Q*L*A-wide(z)*z*B*M;
   if(residual<0){cerr<<"negative slack at "<<i<<": "<<dec(residual)<<"\n";return 1;}
   minslack=min(minslack,residual);
  }
  ensure(index.states.size()==n);
  cout<<k<<" "<<HX<<" "<<HY<<" "<<z<<" "<<T<<" "<<U<<" "<<L<<" "<<n<<" "<<skips<<" "<<matches<<" "<<dec(minslack)<<"\n";
 }catch(const exception &e){cerr<<e.what()<<"\n";return 1;}
}
