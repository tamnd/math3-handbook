---
title: "Ghi chú"
source: content/G13-schemes/10-smooth-morphisms/notes.md
source_hash: "47c5635f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kähler định nghĩa môđun các vi phân của một đại số trong một bài báo dài năm 1953 [@kahler1953]. Theo Illusie, nó không được chú ý nhiều cho đến khi Grothendieck dùng nó một cách rộng rãi [@illusie2025].

Bài báo năm 1947 của Zariski bàn về khái niệm điểm đơn của một đa tạp đại số trừu tượng [@zariski1947]. Xêmina SGA 1 nhắc tên ông cho tiêu chuẩn Jacobi trên một trường, và phát biểu tiêu chuẩn này trên một lược đồ cơ sở bất kỳ (Exposé II, Nhận xét 4.14) [@grothendieck1971]. Xêmina này diễn ra trong các năm 1960 và 1961. Nó định nghĩa một cấu xạ étale là phẳng và không phân nhánh. Định nghĩa của nó về cấu xạ trơn là phần 2 của @thm:smo-etale-local, và Định lý 3.1 trong Exposé III là tiêu chuẩn nâng. Trong những bản ghi đầu tiên của xêmina, các cấu xạ trơn được gọi là “đơn”. Từ này bị bỏ vì nó gây nhầm lẫn, chẳng hạn với các nhóm đơn.

Bộ *Éléments* lấy tính chất nâng làm định nghĩa (17.3.1) [@grothendieck1967]. Hệ quả 17.5.2 ở đó cho dạng với các cấu xạ phẳng và các thớ chính quy hình học. Định lý của lý thuyết số trong @exr:smo-minkowski là của Minkowski [@minkowski1891].

## Đi tiếp từ đây

Chương 11 chứng minh rằng các cấu xạ trơn là phẳng. Các cấu xạ étale của @sec:smo-etale là các tập mở của đối đồng điều étale (G19). Các lũy thừa của $\Omega_{X/S}$ và các ánh xạ $d$ giữa chúng cho đối đồng điều de Rham của một lược đồ. Đối đồng điều của bó chính tắc là chủ đề của đối ngẫu Serre.

Trong Mathlib [@mathlib2026], môđun $\Omega_{B/A}$ là `KaehlerDifferential`, còn `KaehlerDifferential.exact_mapBaseChange_map` và `KaehlerDifferential.exact_kerCotangentToTensor_mapBaseChange` là các dãy của @thm:smo-sequences. Dạng chuẩn là `Algebra.IsStandardSmooth`. Các cấu xạ của các lược đồ là `AlgebraicGeometry.Smooth`, `AlgebraicGeometry.SmoothOfRelativeDimension` và `AlgebraicGeometry.Etale`. Ta không tìm thấy bó $\Omega_{X/S}$ của một cấu xạ của các lược đồ, dãy Euler hay công thức liên hợp trong thư viện này.

## Sách khác

Hartshorne trình bày các vi phân trong Chương II, Mục 8, và các cấu xạ trơn trong Chương III, Mục 10, ở đó trơn bao gồm cả phẳng [@hartshorne1977]. Görtz và Wedhorn định nghĩa các cấu xạ trơn bằng ma trận Jacobi, như ta làm, trong Chương 6 [@gortzwedhorn2010]. Chương 9 trong sách của Matsumura nói về các phép suy dẫn [@matsumura1986]. Vakil có một chương về các vi phân với nhiều ví dụ [@vakil2025]. Stacks Project có những khẳng định tổng quát nhất [@stacksproject2026].
