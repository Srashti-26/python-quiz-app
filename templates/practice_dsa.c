#include<stdio.h>
#define MAX 5
int queue[MAX];
int front = -1;
int rear = -1;

void push(int value){
    if(rear == MAX-1){
        printf("overflow\n");
    }
    else{
        if(front == -1){
            front = front+1;
            rear = rear+1;
            queue[rear] = value;
            printf("%d push into queue", value);
        }
        
    }
}
void pop(){
    if(front == -1 || front>rear){
        printf("underflow");
    }
    else{
        printf("%d is popped from queue", queue[front]);
        front = front+1;
        if(front>rear){
            front = -1;
            rear = -1;
        }   
    }
}
void isempty(){
    if(front == -1){
        printf("queue is empty");
    }
    else{
        printf("queue is not empty");
    }
}
void isfull(){
    if(rear = MAX-1){
        printf("queue is full");
    }
    else{
        printf("queue is not full");
    }
}
void traverse(){
    if(front == -1){
        printf("queue is empty");
    }
    else{
        printf("print elements of stack\n");
        for(int i = front ; i<=rear ; i++){
            printf("%d ", queue[i]);
        }
        printf("\n");
    }
}
int main(){
    int choice, value;
    while(1){
        printf("push\n");
        printf("pull\n");
        printf("isempty\n");
        printf("isfull\n");
        printf("traverse\n");
        printf("enter choice : ");
        scanf("%d", &choice);
        switch(choice)
        {
            case 1:
                printf("enter value");
                scanf("%d", &value);
                push(value);
                break;
            case 2:
                pop();
                break;
            case 3:
                isempty();
                break;
            case 4:
                isfull();
                break;
            case 5:
                traverse();
                break;
            default:
                printf("invalid choice");
        }

    }
}