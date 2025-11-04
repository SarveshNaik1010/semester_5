BEGIN {
    FS=":"; OFS=":"
    line="+-------+------------+-----+-----+-----+-----+-----+-------+"
    print line
    printf("| %-5s | %-10s | %-3s | %-3s | %-3s | %-3s | %-3s | %-5s |\n",
           "Roll", "Name", "S1", "S2", "S3", "S4", "S5", "Grade")
    print line
}
{
    fail=0
    for(i=3; i<=7; i++) {
        if($i < 40) fail=1
    }
    if(fail==1) {
        grade="F"
    } else {
        total=$3+$4+$5+$6+$7
        avg=total/5
        if(avg>=75) grade="A"
        else if(avg>=60) grade="B"
        else if(avg>=50) grade="C"
        else grade="D"
    }
    printf("| %-5s | %-10s | %-3s | %-3s | %-3s | %-3s | %-3s | %-5s |\n",
           $1, $2, $3, $4, $5, $6, $7, grade)
}
END {
    print line
}

