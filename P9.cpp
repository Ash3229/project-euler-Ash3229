#include <iostream>
#include <vector>
#include <cmath>

int main() {
float err;
float mini;
float minj;
float obj;
int cerr = 10;
float c;
for(int i = 1; i<500; i++){
    for(int j = 1; j<500;j++){
        c = std::sqrt((i*i) + (j*j));
        int cint = int(std::sqrt((i*i) + (j*j)));
        obj = i+j;
        //std::cout<<c<<std::endl;
    
    //std::cout<<obj<<std::endl;

    if( c- int(c) ==0 && i+j+c ==1000) {
        std::cout<<c<<std::endl;
        std::cout<<i<<std::endl;
        std::cout<<j<<std::endl;
        long long p = c*i*j;
        std::cout<<p<<std::endl;
        break;
        //std::cout<<"error: "<<cerr<<" i j: "<<i<<" "<<j<<std::endl;
        cerr = abs(obj-1000);
        mini = i;
        minj = j;
    }



      
    }
}
//std::cout<<"error: "<<err<<" i j: "<<mini<<", "<<minj<<std::endl;
}