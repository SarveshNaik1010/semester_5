BEGIN {
    FS=":"; OFS="\t"
    line="+-------+------------+--------------+--------+--------+--------------+"
    print line
    printf("| %-5s | %-10s | %-12s | %-6s | %-6s | %-12s |\n",
           "EmpNo", "Name", "Basic", "DA", "HRA", "Gross")
    print line
}
{
    DA = 0.50 * $3
    HRA = 0.30 * $3
    Gross = $3 + DA + HRA
    printf("| %-5s | %-10s | %-12.2f | %-6.2f | %-6.2f | %-12.2f |\n",
           $1, $2, $3, DA, HRA, Gross)
}
END {
    print line
}
