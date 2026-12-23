---
title: "Ghi chú"
source: content/G13-schemes/11-flat-morphisms/notes.md
source_hash: "bcf83ee5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các môđun phẳng xuất hiện trong bài báo năm 1956 của Serre về hình học đại số và hình học giải tích [@serre1956]. Phụ lục của bài báo định nghĩa chúng bằng tích tensor và dãy khớp. Phụ lục này cũng nghiên cứu các “cặp phẳng” $(A, B)$, trong đó $B$ và $B/A$ phẳng trên $A$. Ví dụ chính như sau: vành địa phương của một đa tạp phức và vành các mầm hàm chỉnh hình tạo thành một cặp như vậy.

Bộ Éléments xây dựng hình học của các cấu xạ phẳng [@grothendieck1965]. Ở đó Định lý 2.4.6 là @thm:flm-open, Hệ quả 6.1.2 là công thức cho các số chiều, và Định lý 6.9.1 là tính phẳng tổng quát. Mệnh đề 2.8.1 là định lý về bao đóng phẳng, cho các môđun tựa mạch lạc trên một đáy chính quy có số chiều $1$.

Phức trong @sec:flm-descent mang tên Amitsur theo bài báo năm 1959 của ông về các đại số đơn và các nhóm đối đồng điều của các trường [@amitsur1959]. Exposé VIII của xêmina SGA 1 có nhan đề “Descente fidèlement plate” [@grothendieck1971]. Định lý 1.1 trong đó là @thm:flm-descent cho các bó tựa mạch lạc và cho mọi cấu xạ phẳng trung thành tựa compact. Xêmina này gọi phép hạ xuống cho các mở rộng Galois là “phép hạ xuống Galois của Weil” (trước Hệ quả 7.6).

## Đi tiếp từ đây

Về các môđun, chương này tiếp nối Chương 5 của A6 cùng với Chương 9 và Chương 12 của A7.

Một họ các lược đồ con đóng của $\mathbb{P}^n$ phẳng trên $T$ là một $T$-điểm của lược đồ Hilbert. Theo @thm:flm-hilbert, lược đồ này là một hợp rời, với một phần cho mỗi đa thức Hilbert (Chương 12). Trong một họ xạ ảnh phẳng, đặc trưng Euler của các thớ là hằng, và đây là một chứng minh thứ hai của @thm:flm-hilbert, bằng đối đồng điều. Phép hạ xuống cũng dùng được cho các lược đồ, khi chúng là afin hoặc có một phân thớ đường dồi dào tương thích. Các dạng của một không gian xạ ảnh là các đa tạp Severi-Brauer, và một nhóm đối đồng điều của nhóm Galois phân loại chúng. Đường conic $Q$ là ví dụ đầu tiên.

Trong Mathlib [@mathlib2026], các cấu xạ phẳng là `AlgebraicGeometry.Flat`, với `AlgebraicGeometry.Flat.iff_flat_stalkMap` cho các vành địa phương, và `Module.FaithfullyFlat` là khái niệm cho các môđun. Định lý `PrimeSpectrum.isOpenMap_comap_of_hasGoingDown_of_finitePresentation` cho @thm:flm-open, và `AlgebraicGeometry.Smooth.of_smooth_fiberToSpecResidueField` là một nửa của @thm:flm-smooth. Nửa còn lại là một instance. Có một khái niệm tổng quát về dữ liệu hạ xuống, `CategoryTheory.Pseudofunctor.DescentData`. Ở đó ta không tìm thấy tính tự do tổng quát, giới hạn phẳng, phức Amitsur ngoài hai ánh xạ đầu tiên của nó, hay phép hạ xuống Galois cho các không gian vectơ.

## Sách khác

Hartshorne trình bày các cấu xạ phẳng ở Chương III, Mục 9, cùng với giới hạn phẳng và định lý về đa thức Hilbert [@hartshorne1977]. Eisenbud và Harris có nhiều hình vẽ và ví dụ về giới hạn phẳng trong Chương II của họ [@eisenbudharris2000]. Về phần đại số, hãy đọc Chương 6 và Chương 14 của Eisenbud [@eisenbud1995]. Görtz và Wedhorn trình bày các cấu xạ phẳng và phép hạ xuống trong Chương 14 [@gortzwedhorn2010]. Vakil có một chương về tính phẳng với nhiều bài tập hay [@vakil2025].
