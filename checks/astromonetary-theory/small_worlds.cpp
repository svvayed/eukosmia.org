// Money that is passed on: every small world, one after the other. (Section 7 and Appendix A.)
//
// Astromonetary Theory: Money Constrained by Physical Law.
// Build and run:   g++ -O3 -o small_worlds small_worlds.cpp && ./small_worlds        (about a minute)
//
// Three stars, each with a ledger of its own, and at most two gifts on each, of one or two units. Star 0 has issued none to
// three units. Every page holds one gift and names, of each other ledger, how much of it its writer has read, together
// with all that stands behind it. We go through every world that can be made like that, and through everything that each
// star may have seen of it, and look for a mistake in the rule: a gift counts if the pages behind it cover it.
// We look for a star that has less than nothing, for a sum that is not what was made, and for honest stars that could
// together pass on more than was made. The paper says that there are 12.7 million such worlds, and no mistake in any.
#include <cstdio>
#include <vector>
#include <set>
#include <array>
#include <algorithm>
using namespace std;
struct G{int to,a; int ref[3];};              // ref[s]=own index
typedef array<vector<G>,3> W;
static long long worlds=0, views=0, badneg=0,badsum=0,badsafe=0,badview=0,voids=0,gifts=0,allowed=0,badlargest=0,honestbad=0;
int cnt[3][2];
int bal(const W&w,int s,const int*k,int M){ // what s has left by the first k[t] pages of each ledger
  int b=(s==0?M:0);
  for(int t=0;t<3;t++)for(int j=0;j<k[t];j++){ if(w[t][j].to==s)b+=cnt[t][j]; if(t==s)b-=cnt[t][j]; }
  return b;}
bool closed(const W&w,const int*k){ for(int t=0;t<3;t++)for(int j=0;j<k[t];j++)for(int u=0;u<3;u++) if(w[t][j].ref[u]>k[u])return false; return true;}
void check(const W&w){
  worlds++;
  for(int M=0;M<=3;M++){
    // counts, in an order in which each page comes after what it names
    bool done[3][2]={{0}}; int left=0; for(int t=0;t<3;t++)left+=w[t].size();
    bool allcovered=true;
    while(left){ bool moved=false;
      for(int t=0;t<3;t++)for(int j=0;j<(int)w[t].size();j++) if(!done[t][j]){
        bool ok=true; for(int u=0;u<3;u++)for(int i=0;i<w[t][j].ref[u];i++) if(!done[u][i])ok=false;
        if(!ok)continue;
        int k[3]={w[t][j].ref[0],w[t][j].ref[1],w[t][j].ref[2]}; // ref[t]==j
        int b=bal(w,t,k,M);
        cnt[t][j]= w[t][j].a<=b ? w[t][j].a : 0; if(!cnt[t][j]){voids++;allcovered=false;} gifts++;
        done[t][j]=true;left--;moved=true;}
      if(!moved){printf("circle\n");return;}
    }
    if(allcovered)allowed++;
    int best[3]={-99,-99,-99}; int k[3];
    for(k[0]=0;k[0]<=(int)w[0].size();k[0]++)for(k[1]=0;k[1]<=(int)w[1].size();k[1]++)for(k[2]=0;k[2]<=(int)w[2].size();k[2]++){
      if(!closed(w,k))continue; views++;
      int sum=0; for(int s=0;s<3;s++){int b=bal(w,s,k,M); sum+=b; if(b<0)badneg++; if(k[s]==(int)w[s].size())best[s]=max(best[s],b);}
      if(sum!=M)badsum++;
    }
    for(int H=1;H<8;H++){int t=0;for(int s=0;s<3;s++)if(H>>s&1)t+=best[s]; if(t>M)badsafe++;}
  }
}
set<vector<int>> seen;
vector<int> key(const W&w){vector<int>v;for(int t=0;t<3;t++){v.push_back(-1);for(auto&g:w[t]){v.push_back(g.to*100+g.a*10);for(int u=0;u<3;u++)v.push_back(g.ref[u]);}}return v;}
void grow(W&w){
  auto kk=key(w); if(!seen.insert(kk).second)return; check(w);
  for(int s=0;s<3;s++) if(w[s].size()<2) for(int to=0;to<3;to++) if(to!=s) for(int a=1;a<=2;a++){
    int o1=(s+1)%3,o2=(s+2)%3; int lo1=0,lo2=0; if(!w[s].empty()){lo1=w[s].back().ref[o1];lo2=w[s].back().ref[o2];}
    for(int r1=lo1;r1<=(int)w[o1].size();r1++)for(int r2=lo2;r2<=(int)w[o2].size();r2++){
      G g; g.to=to;g.a=a;g.ref[s]=w[s].size();g.ref[o1]=r1;g.ref[o2]=r2;
      // closed under naming?
      int k[3]={g.ref[0],g.ref[1],g.ref[2]}; if(!closed(w,k))continue;
      w[s].push_back(g); grow(w); w[s].pop_back(); }
  }
}
int main(){ W w; grow(w);
 printf("worlds %lld (each with 0 to 3 units issued: %lld cases) views %lld gifts %lld void %lld\n",worlds,worlds*4,views,gifts,voids);
 printf("below zero %lld, sum wrong %lld, honest ones pass on too much %lld\n",badneg,badsum,badsafe);
 printf("cases in which every gift counts %lld\n",allowed);
}
