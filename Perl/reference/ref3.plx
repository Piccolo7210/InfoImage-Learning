#!/usr/bin/perl
# referencing a same array with two reference variable
use warnings;
use strict;
my @band = qw(Nike Puma Addidas Venturini);
my $ref1 = \@band;
my $ref2 = \@band;
print "Ref1: {$ref1}\n";
print "Ref2: {$ref2}\n";
print "Before First pop from Ref2: @{$ref2}\n";
pop @{$ref1};


print "First element after pop: ${$ref2}[0]";
