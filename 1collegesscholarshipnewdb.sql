-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Mar 10, 2026 at 11:27 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `1collegesscholarshipnewdb`
--

-- --------------------------------------------------------

--
-- Table structure for table `applytb`
--
#new
CREATE TABLE `paymenttb` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `ApplyId` bigint(20) NOT NULL,
  `UserName` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `ScholarshipName` varchar(250) NOT NULL,
  `SanctionAmount` varchar(250) NOT NULL,
  `PaymentMethod` varchar(250) NOT NULL,
  `TransactionId` varchar(250) NOT NULL,
  `PaymentDate` varchar(250) NOT NULL,
  `Status` varchar(250) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;
#new
CREATE TABLE `applytb` (
  `id` bigint(20) NOT NULL auto_increment,
  `UserName` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `schloarship` varchar(250) NOT NULL,
  `Certificate1` varchar(500) NOT NULL,
  `Certificate2` varchar(500) NOT NULL,
  `SAmount` varchar(20) NOT NULL,
  `Percentage` varchar(250) NOT NULL,
  `SanctionAmount` varchar(250) NOT NULL,
  `Status` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `applytb`
--

INSERT INTO `applytb` (`id`, `UserName`, `Mobile`, `schloarship`, `Certificate1`, `Certificate2`, `SAmount`, `Percentage`, `SanctionAmount`, `Status`) VALUES
(1, '1001', '8148526949', 'Python', '12146015_Wavy_Gen-01_Single-10.png', '178462-OWH94V-709.jpg', '1000', '97', '970.0', 'Approved');

-- --------------------------------------------------------

--
-- Table structure for table `officertb`
--

CREATE TABLE `officertb` (
  `id` bigint(10) NOT NULL auto_increment,
  `Name` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `EmailId` varchar(250) NOT NULL,
  `Address` varchar(500) NOT NULL,
  `UserName` varchar(250) NOT NULL,
  `Password` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `officertb`
--

INSERT INTO `officertb` (`id`, `Name`, `Mobile`, `EmailId`, `Address`, `UserName`, `Password`) VALUES
(1, 'mark', '9087259509', 'fantasypythonprojects@gmail.com', 'Trichy', 'mark', 'mark');

-- --------------------------------------------------------

--
-- Table structure for table `schloartb`
--

CREATE TABLE `schloartb` (
  `id` bigint(10) NOT NULL auto_increment,
  `ScholarshipName` varchar(250) NOT NULL,
  `ScholarshipType` varchar(250) NOT NULL,
  `Announced` varchar(250) NOT NULL,
  `Year` varchar(250) NOT NULL,
  `Amount` varchar(250) NOT NULL,
  `Payment` varchar(250) NOT NULL,
  `Certificate1` varchar(250) NOT NULL,
  `Certificate2` varchar(250) NOT NULL,
  `OtherInfo` varchar(500) NOT NULL,
  `Image` varchar(500) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `schloartb`
--

INSERT INTO `schloartb` (`id`, `ScholarshipName`, `ScholarshipType`, `Announced`, `Year`, `Amount`, `Payment`, `Certificate1`, `Certificate2`, `OtherInfo`, `Image`) VALUES
(1, 'Python', 'Education', 'StateGovernment', '2025', '10000', '1000', 'AAdhar', '12th mark', 'You need to Learn Python', '4732.png');

-- --------------------------------------------------------

--
-- Table structure for table `studenttb`
--

CREATE TABLE `studenttb` (
  `id` bigint(20) NOT NULL auto_increment,
  `RegisterNo` varchar(250) NOT NULL,
  `Name` varchar(250) NOT NULL,
  `Gender` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `Email` varchar(250) NOT NULL,
  `Address` varchar(500) NOT NULL,
  `Department` varchar(250) NOT NULL,
  `Batch` varchar(250) NOT NULL,
  `Year` varchar(250) NOT NULL,
  `Shift` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `studenttb`
--

INSERT INTO `studenttb` (`id`, `RegisterNo`, `Name`, `Gender`, `Mobile`, `Email`, `Address`, `Department`, `Batch`, `Year`, `Shift`) VALUES
(1, '1001', 'mark', 'male', '8148526949', 'fantasypythonprojects@gmail.com', 'Trichy', 'UG', '2025', 'IIIYear', 'Morning');

-- --------------------------------------------------------

--
-- Table structure for table `temptb`
--

CREATE TABLE `temptb` (
  `id` bigint(10) NOT NULL auto_increment,
  `cid` bigint(10) NOT NULL,
  `ScholarshipName` varchar(250) NOT NULL,
  `ScholarshipType` varchar(250) NOT NULL,
  `Announced` varchar(250) NOT NULL,
  `Year` varchar(250) NOT NULL,
  `Amount` varchar(250) NOT NULL,
  `Payment` varchar(250) NOT NULL,
  `Certificate1` varchar(250) NOT NULL,
  `Certificate2` varchar(250) NOT NULL,
  `OtherInfo` varchar(500) NOT NULL,
  `Image` varchar(500) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `temptb`
--

INSERT INTO `temptb` (`id`, `cid`, `ScholarshipName`, `ScholarshipType`, `Announced`, `Year`, `Amount`, `Payment`, `Certificate1`, `Certificate2`, `OtherInfo`, `Image`) VALUES
(1, 1, 'Python', 'Education', 'StateGovernment', '2025', '10000', '1000', 'AAdhar', '12th mark', 'You need to Learn Python', '4732.png');
