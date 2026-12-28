#!/usr/bin/perl
use warnings;
use strict;

open (FH,">","select.txt");
select FH;
print "Program started at: ", scalar localtime,"\n";
sleep 30;
print "Program finished at: ", scalar localtime,"\n";
select STDOUT;
print "Content has been written in the select.txt";

