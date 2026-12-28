#!/usr/bin/perl
#matching.plx
use warnings;
use strict;
# By declaring the local variable
=pod
my $Speech = "Nobody wants to hurt you... 'cept, I do hurt people sometimes, Case.";
print "Match found" if $Speech=~ /you/;
=cut
#By declaring special variable
=pod
$_ = "Nobody wants to hurt you... 'cept, I do hurt people sometimes, Case.";
print "Match found" if /you/;
=cut

#boundary checking
=pod
my $match2 = "Nobody wants to hurt you. Ent+. \\ cepts jasd";
my $input = <>;
chomp($input);
print"Given input is $input";
print "match found" if $match2 =~ /\Q$input\E/;
=cut

=pod
my $match2 = "Nobody wants to hurt you. I";
my $input = <>;
chomp($input);
print"Given input is $input";
print "match found" if $match2 =~ /\b$input\b/;
#print "match found" if $match2 =~ /\s$input\s/;
=cut

#Showing the matched content
my $match3 = "what the user types, for example for passwords:";
my $input = <>;
chomp($input);
print"Given input is $input";
print "match found and the matched text is: $&" if $match3 =~ /$input/;


