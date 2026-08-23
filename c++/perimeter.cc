#include<iostream>

using namespace std;

class perimeter

{

private:

int l,b,a;

public:

void getdata()

{

cin>>l>>b;

}

void displaydata()

{

a=2*(l+b);

cout<< "perimeter is "<<a;

}

};

main()

{

area a1;

a1.getdata();

a1.displaydata();

}
