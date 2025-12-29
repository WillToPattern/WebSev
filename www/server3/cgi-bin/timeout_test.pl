#!/usr/bin/perl

use strict;
use warnings;

# Print HTTP headers
print "Content-Type: text/html\r\n";
print "Status: 200\r\n";
print "\r\n";

# Print HTML response start
print "<html>\n";
print "<head><title>CGI Timeout Test</title></head>\n";
print "<body>\n";
print "<h1>CGI Timeout Test</h1>\n";
print "<p>This script will sleep for 10 seconds to test the timeout mechanism...</p>\n";
print "<p>Server timeout is set to 5 seconds, so this should trigger a timeout error.</p>\n";

# Flush output to ensure headers are sent
STDOUT->flush();

# Sleep for 10 seconds (exceeds the 5-second timeout)
sleep(10);

# This part should never be reached due to timeout
print "<p>If you see this, the timeout did NOT work!</p>\n";
print "</body>\n";
print "</html>\n";
