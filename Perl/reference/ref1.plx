#!/usr/bin/perl
use warnings;
use strict;

my @array = (1,2,3,4,5);
my $array_r = \@array;
print "This is our derefrenced array: @{$array_r}"; # how to derefencing. keep it in curly braces and to get the values we need to keep that sign
for(@{$array_r}){
	print "An element: $_\n";
}
print "The highest element in the array $#{$array_r}"; # return the last index number
print "Reference value: {$array_r}";
