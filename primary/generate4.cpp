// Generates candidate vectors. The separate checker must certify them.
#include <bits/stdc++.h>
using namespace std;
using U=unsigned;
int K,H,HX,FULL;
struct State{
 U x=0,y=0; unsigned short v=0,u=0; unsigned char d=0,e=0;
 bool operator==(const State& b)const{return x==b.x&&y==b.y&&d==b.d&&e==b.e&&v==b.v&&u==b.u;}
};
struct Hasher{
 size_t operator()(State s)const{
  uint64_t t=s.x+(uint64_t(s.y)<<24);
  t^=(s.v+uint64_t(s.u)*65536+s.d*4294967296ULL+s.e*1099511627776ULL)*0x9e3779b97f4a7c15ULL;
  t=(t^(t>>30))*0xbf58476d1ce4e5b9ULL;
  return t^(t>>31);
 }
};
int forb(U x,int d,int H){
 int mask=0;
 for(int i=H-1;i>=0 && !(d>>i&1);--i) mask|=1<<(x>>(4*i)&15);
 return mask;
}
int update(U x,int d,int a,int H){
 int e=0,carry=0;
 for(int i=0;i<H;++i){
  int g=d>>i&1;
  int n=max(carry,int((x>>(4*i)&15)==U(a)))|g;
  e|=(n-carry)<<i;carry=n-g;
 }
 return e|(carry<<H);
}
U put(U x,int a,int H){return (x>>4)|(U(a)<<(4*H-4));}
bool reduce(State &s){
 if(K==4 && (s.d&2))s.d|=1;
 int cv=forb(s.x,s.d,HX);
 s.v|=forb(s.y,s.e,H);
 if(s.u)s.u|=s.v|cv;
 if((s.v|s.u|cv)==FULL)return false;
 int ids[16]={},n=0;int V=0,W=0;
 auto add=[&](int a){
  if(!ids[a]){
   int bit=1<<n;
   ids[a]=++n;
   if(s.v>>a&1)V|=bit;
   if(s.u>>a&1)W|=bit;
  }
  return ids[a]-1;
 };
 auto relabel=[&](U x,int d,int H){
  int j=min(H-2,__builtin_ctz(~U(d)));U t=0;
  for(int i=j;i<H;++i)t|=U(add(x>>(4*i)&15))<<(4*i);
  return t;
 };
 s.x=relabel(s.x,s.d,HX);s.y=relabel(s.y,s.e,H);
 for(int a=0;a<K;++a)if(s.v>>a&1)add(a);
 for(int a=0;a<K;++a)if(s.u>>a&1)add(a);
 s.v=V;s.u=W;return true;
}
vector<U> E,off,mid;
void graph(){
 vector<State> states;size_t cap=1ULL<<(K==4&&H==6?27:(K>=10||K==3)?25:24);
 vector<U> slots(cap,0);
 states.reserve(cap*7/10);
 E.reserve(cap*8);off.reserve(cap*7/10);mid.reserve(cap*7/10);
 auto get=[&](State s){
  size_t id=Hasher{}(s)&(cap-1);
  while(slots[id]){
   if(states[slots[id]-1]==s)return slots[id]-1;
   id=(id+1)&(cap-1);
  }
  if(states.size()>=cap*8/10||states.size()>=(1ULL<<27))throw runtime_error("capacity");
  states.push_back(s);slots[id]=states.size();
  return slots[id]-1;
 };
 State z;z.d=(1<<HX)-1;z.e=(1<<H)-1;get(z);
 for(U i=0;i<states.size();++i){
  State s=states[i];int cf=forb(s.x,s.d,HX);
  auto tagof=[](U x,U a,int H){return ((x>>(4*H-4))==a)+3*(((x>>(4*H-8))&15)==a);};
  U mult=1,tag=0;auto edge=[&](State t){if(reduce(t))E.push_back(get(t)|((mult==1?tag:7+mult)<<27));};
  off.push_back(E.size());
  // Within each unused-letter mask class, successors are equivalent.
  int count[16]={}; int pos[4]={-1,-1,-1,-1};
  int seen=0;
  for(int w=0;w<2;w++){
   U x=w?s.y:s.x; int d=w?s.e:s.d; int H=w?::H:HX;
   for(int j=min(H-2,__builtin_ctz(~U(d)));j<H;j++)seen|=1<<(x>>(4*j)&15);
  }
  for(int a=0;a<K;a++){
   if(seen>>a&1)count[a]=1;
   else{
    int cat=((s.v>>a)&1)+2*((s.u>>a)&1);
    if(pos[cat]<0)pos[cat]=a;
    count[pos[cat]]++;
   }
  }
  for(int a=0;a<K;++a)if(count[a]){
   mult=count[a];
   int b=1<<a;tag=tagof(s.x,a,HX);
   if(!(s.v&b)){
    State t=s;t.x=put(s.x,a,HX);t.d=s.d>>1;t.e=update(s.y,s.e,a,H);t.u|=b|cf;edge(t);
   }
   tag=tagof(s.y,a,H); if(!s.u&&!(cf&b)){
    State t=s;t.y=put(s.y,a,H);t.e=s.e>>1;t.d=update(s.x,s.d,a,HX);t.v|=b;
    if(t.d>>(HX-1))edge(t);
   }
  }
  mid.push_back(E.size());
  for(int a=0;a<K;++a)if(count[a]&&!((cf|s.v|s.u)>>a&1)){
   mult=count[a];
   tag=tagof(s.x,a,HX)+tagof(s.y,a,H);State t;t.x=put(s.x,a,HX);t.y=put(s.y,a,H);
   t.d=(update(s.x,s.d,a,HX)>>1)|(1<<(HX-1));
   t.e=(update(s.y,s.e,a,H)>>1)|(1<<(H-1));edge(t);
  }
 }
 off.push_back(E.size());
 cerr<<K<<" "<<H<<" states "<<states.size()<<" edges "<<E.size()<<endl;
}
int main(int argc,char**argv){
 if(argc!=8)return 2; K=atoi(argv[1]);if(K!=4)return 2;H=atoi(argv[2]);HX=H+(K==3||K==4);if(H<3||H>6)return 2;FULL=(1<<K)-1;graph();
 int n=mid.size(); vector<double> x(n,1),y(n);
 double target=atof(argv[3]); int its=atoi(argv[4]);
 for(int arg=5;arg<argc;arg+=3){double tx=atof(argv[arg+1]),ty=atof(argv[arg+2]); double W[128];for(int i=0;i<128;i++)W[i]=i>=9?i-7:pow(tx,i%3)*pow(ty,(i/3)%3);
  double z=atoi(argv[arg])*1e-6,lam=pow(K*z*pow(tx*ty,1.0/K),2/target),b=z*z/lam,g=1;
  for(int it=0;it<its;it++){
   #pragma omp parallel for schedule(static)
   for(int i=0;i<n;i++){
    double f=0,m=0;
    for(U j=off[i];j<mid[i];++j)f+=x[E[j]&0x7ffffff]*W[E[j]>>27];
    for(U j=mid[i];j<off[i+1];++j)m+=x[E[j]&0x7ffffff]*W[E[j]>>27];
    y[i]=(z*f+b*m)/g;
   }
   g*=y[0]/x[0];
   if(arg==5 && it==0)g=1;
   if(it%2==0 && it<its-15){
    double corr=pow(g,1.0/target);
    lam*=corr;b=z*z/lam;g=1;
   }
   x.swap(y);
  }
  double upper=0,lower=1;
  vector<uint64_t> v(n);
  for(int i=0;i<n;++i)v[i]=llround(1e14*x[i]/x[0]);
  for(int i=0;i<n;++i){
   double f=0,m=0;
   for(U j=off[i];j<mid[i];++j)f+=v[E[j]&0x7ffffff]*W[E[j]>>27];
   for(U j=mid[i];j<off[i+1];++j)m+=v[E[j]&0x7ffffff]*W[E[j]>>27];
   double l=z*z*m/(v[i]-z*f);
   upper=max(upper,l);lower=min(lower,l);
  }
  cout<<K<<" "<<H<<" "<<argv[arg]<<setprecision(14)<<" "<<lower<<" "<<upper<<" "<<(2*log(K*z)+2*log(tx*ty)/K)/log(upper)<<" "<<tx<<" "<<ty<<" min "<<*min_element(v.begin(),v.end())<<endl;
  if(getenv("SAVE") && arg+3==argc){
   string fname=to_string(K)+"_"+to_string(H)+"_"+argv[arg]+".bin";
   ofstream out(fname,ios::binary);out.write((char*)v.data(),n*8);
  }
 }
 return 0;
}
