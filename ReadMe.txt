This scanner program will parse input from the command line with a file path argument that the user must provide.
The program then begins a scan log and begins scanning the objects path argument to determine if the path leads to a
file or a folder. If the object path leads to a folder, the program loops/scans through all the files. When the scanning
process begins the "scan_file" function opens the file in read mode with an argument to prevent the scanner from
crashing if it comes across unfamiliar characters. The function enumerates as it loops through each line to have a
corresponding number associated with the line. The proceeding nested loop loops through the dictionary to compare the
pattern in each line of the file using re.search(). When the pattern matches the function outputs a formatted finding.