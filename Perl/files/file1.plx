#!/usr/bin/perl
use warnings;
use strict;

open FH, "example.txt" or die $!;
my $line_count=0;

while(<FH>){
	print ++$line_count.":" ;
	print "$_";
}


