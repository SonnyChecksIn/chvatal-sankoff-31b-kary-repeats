// Second arithmetic pass for k=4 only. Reuse the packed solver graph, with
// its grouped-letter tags. No power iteration or floating-point weights.
#define main unused_search_main
#include "generate4.cpp"
#undef main
using I=__int128_t;
string digits(I x){if(x<10)return string(1,char('0'+x));return digits(x/10)+char('0'+x%10);}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 K=4;H=6;HX=7;FULL=15;
 graph();
 size_t n=mid.size();
 if(n!=81207859||E.size()!=526235237)return 2;
 vector<uint32_t> w(n);
 ifstream f(argv[1],ios::binary);
 for(auto& x:w){
    x=0;
    for(int j=0;j<4;++j){
       int c=f.get();if(c==EOF)return 2;
       x+=uint32_t(c)<<(8*j);
    }
    if(x==0||x>1000000000)return 2;
 }
 if(f.get()!=EOF)return 2;
 const I lambda=244322703; // denominator 10^9
 // z=37/250. Multiply inequalities by 250^2 * L * 10^8.
 I least=I(1)<<120;
 uint64_t ns=0,nm=0;
 for(size_t i=0;i<n;++i){
   I s=I(250)*250*lambda*100000000*w[i];
   for(U j=off[i];j<off[i+1];++j){
      U tag=E[j]>>27, t=E[j]&0x7ffffff;
      if(tag>10||t>=n)return 2;
      bool match=j>=mid[i];
      U copies=tag>=9?tag-7:1;
      if(tag>=9)tag=0;
      U a=tag%3,b=tag/3;
      if(!match&&(a>1||b>1))return 2;
      I g=I(copies)*100000000;
      for(U k=0;k<a;++k)g=g/100*113;
      for(U k=0;k<b;++k)g=g/100*107;
      s-=g*w[t]*(match?I(37)*37*1000000000:I(37)*250*lambda);
      (match?nm:ns)+=copies;
   }
   if(s<=0){cerr<<"bad state "<<i<<"\n";return 1;}
   least=min(least,s);
 }
 cout<<n<<" "<<ns<<" "<<nm<<" "<<digits(least*160000)<<"\n";
}
