#!/usr/bin/perl
use warnings;
use strict;

open (IN,"<","example.txt") or die "Error: $!\n";
open (OUT,">","writing.txt") or die "Error opening writing files: $!\n";

while(<IN>){
print OUT $_;
}
