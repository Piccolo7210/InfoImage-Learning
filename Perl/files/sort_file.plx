#!/usr/bin/perl
use warnings;
use strict;
#Sorting an alphabetical content
=pod
open (IN1,"<","example.txt") or die "File can not be accessed, Due to: $!\n";
my @unsorted = <IN1>;
open (OUT1,">","sorted_example.txt") or die "File can not be accessed: $!\n";
print OUT1 sort @unsorted;
print "Sorting the Example.txt is done \n";
=cut

open (IN1,"<","number.txt") or die "File can not be accessed, Due to: $!\n";
my @unsorted = <IN1>;
open (OUT1,">","sorted_number.txt") or die "File can not be accessed: $!\n";
print OUT1 sort @unsorted;
print "Sorting the Example.txt is done \n";
