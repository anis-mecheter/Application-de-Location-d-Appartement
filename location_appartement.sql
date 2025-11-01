-- phpMyAdmin SQL Dump
-- version 4.7.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Oct 31, 2025 at 03:43 PM
-- Server version: 5.7.17
-- PHP Version: 5.6.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `location_appartement`
--

-- --------------------------------------------------------

--
-- Table structure for table `utilisateurs`
--

CREATE TABLE `utilisateurs` (
  `id` int(11) NOT NULL,
  `nom` varchar(255) NOT NULL,
  `prenom` varchar(255) NOT NULL,
  `date_naissance` varchar(100) NOT NULL,
  `email` varchar(255) NOT NULL,
  `num_tel` varchar(20) NOT NULL,
  `nin` varchar(20) NOT NULL,
  `ville` varchar(100) NOT NULL,
  `commune` varchar(100) NOT NULL,
  `type_appartement` varchar(10) NOT NULL
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Dumping data for table `utilisateurs`
--

INSERT INTO `utilisateurs` (`id`, `nom`, `prenom`, `date_naissance`, `email`, `num_tel`, `nin`, `ville`, `commune`, `type_appartement`) VALUES
(7, 'Anis', 'Mecheter', '05/05/2004', 'sssss@dddd.ddd', '0543221155', '098765432323', 'Oum El Bouaghi', 'Oum El Bouaghi', 'F3'),
(20, 'www', 'www', '2007-3-3', 'jjsjjs34@gmail.com', '0654334455', '223344332211', 'Biskra', 'Biskra', 'F3'),
(10, 'Ahmed', 'Mecheter', '3/2/1988', 'dfrr@hju.kkk', '0543678765', '112233445566', 'Chlef', 'Bénairia', 'F3'),
(11, 'ahsen', 'ahsen', '3/2/2004', 'ffd@gmmmm.vv', '0677665544', '112233445566', 'Alger', 'Chéraga', 'F3'),
(12, 'Mohammed', 'Ben Ahmed', '3/9/1992', 'erd3@ftdd.nn', '0675432333', '345445342222', 'Laghouat', 'Ksar El Hirane', 'F3'),
(13, 'Walid', 'ccffdd', '5/5/2004', 'sdre@ghyt.jjj', '0543236787', '767654548899', 'Laghouat', 'Laghouat', 'F3'),
(14, 'zino', 'ccdd', '5/7/2009', 'freds@.iuy.com', '0555443322', '123466577883', 'Chlef', 'Chlef', 'F3'),
(16, 'hocine', 'ahmed', '3/7/2006', 'frd@ghgh.bbb', '0677554433', '234234234566', 'Béjaïa', 'Béjaïa', 'F4'),
(27, 'wassim', 'saif', '2004-3-3', 'dd@dddd.ddd', '0766554433', '111122223333', 'Batna', 'Batna', 'F2'),
(21, 'houssam', 'yamen', '2005-1-1', 'dsds33@hhh.mmm', '0564333333', '111111112222', 'Chlef', 'Chlef', 'F3'),
(22, 'Zaki', 'Zakaria', '21/07/2006', 'Zak11@gmail.com', '0780995460', '222233331144', 'Jijel', 'Taher', 'F3'),
(23, 'Samy', 'Sth', '5/2/2005', 'samh@gmail.com', '0580994311', '200320042005', 'Bouira', 'Bouira', 'F4'),
(24, 'Otman', 'Ahsen', '14/5/2003', 'otman@gmail.com', '0656801942', '665522331111', 'Alger', 'Bab El Oued', 'F3'),
(25, 'Aymen', 'Amine', '4/4/2009', 'Aymen18@gmail.com', '0781889031', '433421122222', 'Oran', 'Arzew', 'F2'),
(26, 'Omar', 'mkt', '1/1/1999', 'oamr333@gmail.com', '0590334021', '776677667766', 'Annaba', 'Annaba', 'F4');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `utilisateurs`
--
ALTER TABLE `utilisateurs`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `utilisateurs`
--
ALTER TABLE `utilisateurs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
