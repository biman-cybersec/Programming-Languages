# include <stdio.h>
int main (){
    // this is the program created to demonstrate the use of conditional statement.
    
    // ladder style can be used but it depends on the case of the program for which it is being used.
    int num1, num2, num3 ;
    printf("Enter the numbers to compare with :");
    scanf("%d\n%d\n%d",&num1,&num2,&num3);
    if ((num1>num2) && (num1>num3)){
        printf("%d is the greatest number among %d, %d, %d.",num1,num1,num2,num3);
    }
    else if ((num2>num1) && (num2>num3)){
        printf("%d is the greatest number among %d, %d, %d.",num2,num1,num2,num3);
    }
    else {
        printf("%d is the greatest number among %d, %d, %d.",num3,num1,num2,num3);
    }

    return 0;
}