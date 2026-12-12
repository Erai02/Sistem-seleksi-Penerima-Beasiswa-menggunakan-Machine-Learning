-- phpMyAdmin SQL Dump
-- version 6.0.0-dev+20260426.ddf4e99390
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Dec 11, 2026 at 04:06 PM
-- Server version: 8.4.3
-- PHP Version: 8.3.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `spk_beasiswa`
--

-- --------------------------------------------------------

--
-- Table structure for table `detail_bobot`
--

CREATE TABLE `detail_bobot` (
  `id_perhitungan` int NOT NULL,
  `id_kriteria` int NOT NULL,
  `bobot_awal` decimal(8,4) NOT NULL,
  `jenis_wp` varchar(10) NOT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `detail_perhitungan_wp`
--

CREATE TABLE `detail_perhitungan_wp` (
  `id_perhitungan` int NOT NULL,
  `id_mahasiswa` int NOT NULL,
  `id_kriteria` int NOT NULL,
  `nilai_konversi_wp` decimal(10,4) NOT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `detail_prediksi`
--

CREATE TABLE `detail_prediksi` (
  `id_prediksi` int NOT NULL,
  `id_kriteria` int NOT NULL,
  `nilai_input` decimal(10,4) NOT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `hasil_prediksi`
--

CREATE TABLE `hasil_prediksi` (
  `id_prediksi` int NOT NULL,
  `id_model` int NOT NULL,
  `id_mahasiswa` int DEFAULT NULL,
  `hasil_prediksi` varchar(20) NOT NULL,
  `probabilitas` decimal(5,4) DEFAULT NULL,
  `tanggal_prediksi` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP
) ;

-- --------------------------------------------------------

--
-- Table structure for table `hasil_wp`
--

CREATE TABLE `hasil_wp` (
  `id_perhitungan` int NOT NULL,
  `id_mahasiswa` int NOT NULL,
  `nilai_s` decimal(20,10) NOT NULL,
  `nilai_v` decimal(20,10) NOT NULL,
  `ranking` int NOT NULL,
  `status_kelayakan` varchar(20) DEFAULT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `kriteria`
--

CREATE TABLE `kriteria` (
  `id_kriteria` int NOT NULL,
  `kode_kriteria` varchar(10) NOT NULL,
  `nama_kriteria` varchar(50) NOT NULL,
  `jenis` varchar(10) NOT NULL,
  `bobot_default` decimal(5,2) NOT NULL,
  `deskripsi` varchar(255) DEFAULT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `mahasiswa`
--

CREATE TABLE `mahasiswa` (
  `id_mahasiswa` int NOT NULL,
  `kode_mahasiswa` varchar(20) NOT NULL,
  `nama_mahasiswa` varchar(100) DEFAULT NULL,
  `program_studi` varchar(100) DEFAULT NULL,
  `semester` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `model_ml`
--

CREATE TABLE `model_ml` (
  `id_model` int NOT NULL,
  `id_perhitungan` int NOT NULL,
  `algoritma` varchar(50) NOT NULL,
  `versi_model` varchar(30) NOT NULL,
  `tanggal_latih` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `rasio_uji` decimal(4,3) NOT NULL,
  `random_state` int NOT NULL,
  `akurasi` decimal(5,4) DEFAULT NULL,
  `lokasi_model` varchar(255) DEFAULT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `penilaian`
--

CREATE TABLE `penilaian` (
  `id_penilaian` int NOT NULL,
  `id_mahasiswa` int NOT NULL,
  `id_kriteria` int NOT NULL,
  `id_skala` int NOT NULL,
  `nilai_asli` decimal(15,4) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `perhitungan_wp`
--

CREATE TABLE `perhitungan_wp` (
  `id_perhitungan` int NOT NULL,
  `id_user` int NOT NULL,
  `tanggal_perhitungan` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `keterangan` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `roles`
--

CREATE TABLE `roles` (
  `id_role` int NOT NULL,
  `nama_role` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `roles`
--

INSERT INTO `roles` (`id_role`, `nama_role`) VALUES
(3, 'Admin'),
(4, 'Penilai'),
(5, 'Pimpinan');

-- --------------------------------------------------------

--
-- Table structure for table `skala_penilaian`
--

CREATE TABLE `skala_penilaian` (
  `id_kriteria` int NOT NULL,
  `id_skala` int NOT NULL,
  `kategori` varchar(100) NOT NULL,
  `nilai_konversi` decimal(10,4) NOT NULL
) ;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id_user` int NOT NULL,
  `id_role` int NOT NULL,
  `nama_user` varchar(100) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `detail_bobot`
--
ALTER TABLE `detail_bobot`
  ADD PRIMARY KEY (`id_perhitungan`,`id_kriteria`),
  ADD KEY `id_kriteria` (`id_kriteria`);

--
-- Indexes for table `detail_perhitungan_wp`
--
ALTER TABLE `detail_perhitungan_wp`
  ADD PRIMARY KEY (`id_perhitungan`,`id_mahasiswa`,`id_kriteria`),
  ADD KEY `id_perhitungan` (`id_perhitungan`,`id_kriteria`);

--
-- Indexes for table `detail_prediksi`
--
ALTER TABLE `detail_prediksi`
  ADD PRIMARY KEY (`id_prediksi`,`id_kriteria`),
  ADD KEY `id_kriteria` (`id_kriteria`);

--
-- Indexes for table `hasil_prediksi`
--
ALTER TABLE `hasil_prediksi`
  ADD PRIMARY KEY (`id_prediksi`),
  ADD KEY `id_model` (`id_model`),
  ADD KEY `id_mahasiswa` (`id_mahasiswa`);

--
-- Indexes for table `hasil_wp`
--
ALTER TABLE `hasil_wp`
  ADD PRIMARY KEY (`id_perhitungan`,`id_mahasiswa`),
  ADD KEY `id_mahasiswa` (`id_mahasiswa`);

--
-- Indexes for table `kriteria`
--
ALTER TABLE `kriteria`
  ADD PRIMARY KEY (`id_kriteria`),
  ADD UNIQUE KEY `kode_kriteria` (`kode_kriteria`);

--
-- Indexes for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  ADD PRIMARY KEY (`id_mahasiswa`),
  ADD UNIQUE KEY `kode_mahasiswa` (`kode_mahasiswa`);

--
-- Indexes for table `model_ml`
--
ALTER TABLE `model_ml`
  ADD PRIMARY KEY (`id_model`),
  ADD UNIQUE KEY `versi_model` (`versi_model`),
  ADD KEY `id_perhitungan` (`id_perhitungan`);

--
-- Indexes for table `penilaian`
--
ALTER TABLE `penilaian`
  ADD PRIMARY KEY (`id_penilaian`),
  ADD UNIQUE KEY `id_mahasiswa` (`id_mahasiswa`,`id_kriteria`),
  ADD KEY `id_kriteria` (`id_kriteria`,`id_skala`);

--
-- Indexes for table `perhitungan_wp`
--
ALTER TABLE `perhitungan_wp`
  ADD PRIMARY KEY (`id_perhitungan`),
  ADD KEY `id_user` (`id_user`);

--
-- Indexes for table `roles`
--
ALTER TABLE `roles`
  ADD PRIMARY KEY (`id_role`),
  ADD UNIQUE KEY `nama_role` (`nama_role`);

--
-- Indexes for table `skala_penilaian`
--
ALTER TABLE `skala_penilaian`
  ADD PRIMARY KEY (`id_kriteria`,`id_skala`),
  ADD UNIQUE KEY `id_kriteria` (`id_kriteria`,`kategori`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id_user`),
  ADD UNIQUE KEY `username` (`username`),
  ADD KEY `id_role` (`id_role`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `hasil_prediksi`
--
ALTER TABLE `hasil_prediksi`
  MODIFY `id_prediksi` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `kriteria`
--
ALTER TABLE `kriteria`
  MODIFY `id_kriteria` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  MODIFY `id_mahasiswa` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `model_ml`
--
ALTER TABLE `model_ml`
  MODIFY `id_model` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `penilaian`
--
ALTER TABLE `penilaian`
  MODIFY `id_penilaian` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `perhitungan_wp`
--
ALTER TABLE `perhitungan_wp`
  MODIFY `id_perhitungan` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `roles`
--
ALTER TABLE `roles`
  MODIFY `id_role` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id_user` int NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `detail_bobot`
--
ALTER TABLE `detail_bobot`
  ADD CONSTRAINT `detail_bobot_ibfk_1` FOREIGN KEY (`id_perhitungan`) REFERENCES `perhitungan_wp` (`id_perhitungan`),
  ADD CONSTRAINT `detail_bobot_ibfk_2` FOREIGN KEY (`id_kriteria`) REFERENCES `kriteria` (`id_kriteria`);

--
-- Constraints for table `detail_perhitungan_wp`
--
ALTER TABLE `detail_perhitungan_wp`
  ADD CONSTRAINT `detail_perhitungan_wp_ibfk_1` FOREIGN KEY (`id_perhitungan`,`id_mahasiswa`) REFERENCES `hasil_wp` (`id_perhitungan`, `id_mahasiswa`),
  ADD CONSTRAINT `detail_perhitungan_wp_ibfk_2` FOREIGN KEY (`id_perhitungan`,`id_kriteria`) REFERENCES `detail_bobot` (`id_perhitungan`, `id_kriteria`);

--
-- Constraints for table `detail_prediksi`
--
ALTER TABLE `detail_prediksi`
  ADD CONSTRAINT `detail_prediksi_ibfk_1` FOREIGN KEY (`id_prediksi`) REFERENCES `hasil_prediksi` (`id_prediksi`),
  ADD CONSTRAINT `detail_prediksi_ibfk_2` FOREIGN KEY (`id_kriteria`) REFERENCES `kriteria` (`id_kriteria`);

--
-- Constraints for table `hasil_prediksi`
--
ALTER TABLE `hasil_prediksi`
  ADD CONSTRAINT `hasil_prediksi_ibfk_1` FOREIGN KEY (`id_model`) REFERENCES `model_ml` (`id_model`),
  ADD CONSTRAINT `hasil_prediksi_ibfk_2` FOREIGN KEY (`id_mahasiswa`) REFERENCES `mahasiswa` (`id_mahasiswa`);

--
-- Constraints for table `hasil_wp`
--
ALTER TABLE `hasil_wp`
  ADD CONSTRAINT `hasil_wp_ibfk_1` FOREIGN KEY (`id_perhitungan`) REFERENCES `perhitungan_wp` (`id_perhitungan`),
  ADD CONSTRAINT `hasil_wp_ibfk_2` FOREIGN KEY (`id_mahasiswa`) REFERENCES `mahasiswa` (`id_mahasiswa`);

--
-- Constraints for table `model_ml`
--
ALTER TABLE `model_ml`
  ADD CONSTRAINT `model_ml_ibfk_1` FOREIGN KEY (`id_perhitungan`) REFERENCES `perhitungan_wp` (`id_perhitungan`);

--
-- Constraints for table `penilaian`
--
ALTER TABLE `penilaian`
  ADD CONSTRAINT `penilaian_ibfk_1` FOREIGN KEY (`id_mahasiswa`) REFERENCES `mahasiswa` (`id_mahasiswa`),
  ADD CONSTRAINT `penilaian_ibfk_2` FOREIGN KEY (`id_kriteria`,`id_skala`) REFERENCES `skala_penilaian` (`id_kriteria`, `id_skala`);

--
-- Constraints for table `perhitungan_wp`
--
ALTER TABLE `perhitungan_wp`
  ADD CONSTRAINT `perhitungan_wp_ibfk_1` FOREIGN KEY (`id_user`) REFERENCES `users` (`id_user`);

--
-- Constraints for table `skala_penilaian`
--
ALTER TABLE `skala_penilaian`
  ADD CONSTRAINT `skala_penilaian_ibfk_1` FOREIGN KEY (`id_kriteria`) REFERENCES `kriteria` (`id_kriteria`);

--
-- Constraints for table `users`
--
ALTER TABLE `users`
  ADD CONSTRAINT `users_ibfk_1` FOREIGN KEY (`id_role`) REFERENCES `roles` (`id_role`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
