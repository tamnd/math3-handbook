---
title: Ghi chú
source: content/G2-classical-geometry/09-projective-maps/notes.md
source_hash: "d69f9895"
translator: agent
reviewed_by: ""
---

## Lịch sử

Girard Desargues nghiên cứu các cônic như ảnh của một đường tròn qua phép chiếu xuyên tâm, trong một chuyên luận ngắn năm 1639 [@field1987]. Blaise Pascal đọc nó, và năm 1640, khi mười sáu tuổi, ông in một bài luận dài một trang về cônic với định lý về hình lục giác [@pascal1640]. Charles Julien Brianchon chứng minh định lý đối ngẫu năm 1806 bằng cực và đường đối cực [@brianchon1806]. Jean-Victor Poncelet viết chuyên luận về các tính chất xạ ảnh của các hình khi là tù binh chiến tranh ở Nga, và in nó năm 1822 [@poncelet1822]. Ông biến phép chiếu xuyên tâm và phép đối cực thành các công cụ chính của hình học.

August Ferdinand Möbius đưa ra tọa độ thuần nhất trong phép tính trọng tâm của ông năm 1827, và cùng với chúng là tỉ số kép và các ánh xạ xạ ảnh của mặt phẳng [@mobius1827]. Jakob Steiner dựng các cônic từ các chùm đường thẳng xạ ảnh năm 1832 (@thm:pmap-steiner) [@steiner1832]. Karl Georg Christian von Staudt loại bỏ những ý tưởng mêtric cuối cùng năm 1847: ông định nghĩa phép xạ ảnh bằng hàng điểm điều hòa và dựng tọa độ chỉ từ quan hệ liên thuộc [@staudt1847]. Emil Artin trình bày định lý cơ bản theo cách hiện đại, với các ánh xạ nửa tuyến tính trên một vành chia bất kỳ [@artin1957].

## Đi tiếp từ đây

Chương 10 dựng mặt phẳng hyperbolic từ một dạng có ký số $(2, 1)$. Chương 12 đặt nó vào bên trong một cônic của $\mathbb{RP}^2$ thành mô hình Klein. Ở đó các đường thẳng là các dây cung, các phép đẳng cự là các ánh xạ xạ ảnh giữ nguyên cônic, và khoảng cách là một nửa lôgarit của một tỉ số kép. Chương 11 dùng tỉ số kép của bốn số phức, chính là tỉ số kép của $\mathbf{P}^1(\mathbb{C})$. Ánh xạ xạ ảnh của bốn điểm trong @alg:pmap-four-points là phép đồng ảnh (homography) của thị giác máy tính, công cụ nắn thẳng các bức ảnh và ghép chúng thành ảnh toàn cảnh.

## Sách khác

Richter-Gebert trình bày hình học xạ ảnh với định thức và tỉ số kép là các công cụ chính, và đưa ra nhiều chứng minh bằng tính toán thuộc loại được dùng ở đây [@richtergebert2011]. Stillwell trình bày ánh xạ xạ ảnh và tỉ số kép trong một khóa học ngắn về bốn con đường đi vào hình học [@stillwell2005]. Coxeter và Greitzer trình bày các định lý cổ điển kèm hình vẽ trong các chương 3 và 6 của sách [@coxeter1967].

Mathlib có `Projectivization.map`, ánh xạ giữa các không gian xạ ảnh cho bởi một ánh xạ nửa tuyến tính đơn ánh. Nhóm $\mathrm{PGL}_n(R)$ là `Matrix.ProjGenLinGroup`, và `PGL.mk_smul_mk` cho tác động của nó trên $\mathbf{P}(K^n)$ với một trường $K$. Khai báo instance `generalLinearGroup_is_two_pretransitive` nói rằng tác động này đưa hai điểm phân biệt bất kỳ đến hai điểm phân biệt bất kỳ. Chúng tôi không tìm thấy tỉ số kép, cônic xạ ảnh hay phát biểu nào của định lý Pascal trong đó [@mathlib2026].
