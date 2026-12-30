# include <stdio.h>
int main(){
    int a,b,sum ;
    printf("Enter two numbers to find the sum:");
    scanf("%d\n%d",&a,&b);
    sum = a + b ;
    printf("The sum of %d and %d is: %d",a,b,sum);
    return 0 ;
}