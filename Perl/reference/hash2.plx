#!/usr/bin/perl
use warnings;
use strict;

print "Give me a name: "; 
my $name = <>;
chomp $name;
print "Address: "; 
my $address = <>;
chomp $address;
print "Contact: "; 
my $phone = <>;
chomp $phone;
my %addressbook;

$addressbook{$name} = {
 	address =>  $address,
	phone => $phone
 	
 };

if (exists $addressbook{$name}){
print "$name\n";
print "Address: $addressbook{$name}{address}\n";
}

