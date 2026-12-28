#!/usr/bin/perl

use warnings;
use strict;

open (FILE, "<", "example.txt") or die "Error:  $!" ;

my @last2;

while (<FILE>) {
push @last2, $_; # Add to the end
shift @last2 if @last2 > 2; # Take from the beginning
}
print "Last two lines:\n", @last2;
