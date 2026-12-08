
#include <iostream>
#include <cstring>
#include <string>
#include <cstdlib>
using namespace std;

// Issue 1: Potential buffer overflow
void unsafeCopy(const char* input)
{
    char buffer[8];
    strcpy(buffer, input);
    cout << buffer << endl;
}

// Issue 2: Division by zero
int calculateAverage(int total, int count)
{
    return total / count;
}

// Issue 3: Array index out of bounds
void accessArray()
{
    int marks[3] = {70, 80, 90};
    int index = 5;
    cout << marks[index] << endl;
}

// Issue 4: Memory leak
void memoryLeak()
{
    int* data = new int[10];
    data[0] = 100;
    // Missing delete[]
}

// Issue 5: Command injection risk
void executeCommand(string userInput)
{
    string command = "echo " + userInput;
    system(command.c_str());
}

// Issue 6: Missing virtual destructor
class Base
{
public:
    virtual void display()
    {
        cout << "Base class" << endl;
    }
};

class Derived : public Base
{
public:
    void display() override
    {
        cout << "Derived class" << endl;
    }
};

int main()
{
    cout << "C++ Security Testing Fixture" << endl;
    return 0;
}
