---
title: "Ghi chú"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/notes.md
source_hash: "73452743"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1857, Riemann đặt câu hỏi: có bao nhiêu hàm trên một mặt có nhiều nhất các cực điểm đơn tại các điểm cho trước? Ông tìm được một cận dưới [@riemann1857]. Học trò của ông là Roch xác định được số đó năm 1865 [@roch1865]. Cả hai đều làm việc với các tích phân trên các mặt trên $\mathbb{C}$. Năm 1874, Brill và Noether trình bày lý thuyết này bằng các nhóm điểm mà các đường cong khác cắt ra trên một đường cong phẳng [@brillnoether1874]. Cận cho các ước đặc biệt trong @exr:cdiv-clifford bắt nguồn từ Clifford [@clifford1878b].

Năm 1882, Dedekind và Weber xây dựng lý thuyết từ trường các hàm, không dùng đến các mặt, với các iđêan của các vành gồm các phần tử nguyên của nó [@dedekindweber1882]. Mục 8.2 đi theo ý tưởng của họ: các điểm của một đường cong có thể được tìm lại trong trường của nó. Năm 1891, Hurwitz nghiên cứu các phủ của mặt cầu với các điểm rẽ nhánh cho trước [@hurwitz1891a]. Năm 1938, Weil công bố một chứng minh đại số của định lý Riemann-Roch trong một bức thư gửi Hasse [@weil1938]. Các dạng tuyến tính trên các phân bố ở Mục 8.6, và chứng minh rằng chúng có số chiều $1$ trên trường các hàm, thuộc về hướng này. Năm 1968, Tate định nghĩa thặng dư bằng vết của một giao hoán tử. Chứng minh của ông cho định lý thặng dư đúng trong mọi đặc số [@tate1968], và bạn sẽ thực hiện chứng minh đó trong @exr:cdiv-tate.

## Đi tiếp từ đây

Chương 9 tìm giống của một đường cong phẳng kỳ dị. Chương đó so sánh các vi phân của @prop:cdiv-plane-differentials trên đường cong với các vi phân trên mô hình trơn của nó. Chương 12 mô tả các lớp ước bằng các phân thớ đường, và chứng tỏ rằng một đường cong trơn đầy đủ là xạ ảnh. Tập T4 nghiên cứu các đường cong có giống $1$ và nhóm trên các điểm của chúng, mà @exr:cdiv-cubic-classes tìm thấy trong nhóm lớp. Với một đường cong có giống bất kỳ, nhóm $\operatorname{Cl}^0(C)$ là nhóm các điểm của một đa tạp xạ ảnh, gọi là đa tạp Jacobi của đường cong. Tập T10 viết về các đa tạp như thế với một luật nhóm.

Trong ngôn ngữ của các lược đồ, $L(D)$ là không gian các lát cắt toàn cục của một phân thớ đường $\mathcal{O}(D)$. Không gian $\mathcal{R}/(\mathcal{R}(D) + k(C))$ là nhóm đối đồng điều thứ nhất của nó, và @eq:cdiv-serre-duality là định lý đối ngẫu của Serre cho một đường cong.

Trong Mathlib [@mathlib2026] cấp của một phần tử của một vành định giá rời rạc là `IsDiscreteValuationRing.addVal`. Định lý `IsIntegralClosure.finite` nói rằng bao đóng nguyên trong một mở rộng tách được là hữu hạn. Đẳng thức của @thm:cdiv-degree có một kết quả gần với nó là `Ideal.sum_ramification_inertia_eq_finrank` cho các đại số phẳng hữu hạn. Theo như ta biết, Mathlib chưa có định lý Riemann-Roch cho đường cong.

## Sách khác

Fulton trình bày các đường cong phẳng trên một trường đóng đại số cho đến định lý Riemann-Roch [@fulton1969]. Shafarevich chứng minh định lý trong Chương 3, Mục 7 của lần xuất bản thứ ba, với các thặng dư và một định lý đối ngẫu [@shafarevich2013]. Serre có chứng minh bằng các phân bố trong Chương II, và ở đó ông cũng chứng minh công thức thặng dư [@serre1959]. Stichtenoth làm việc với trường các hàm ngay từ đầu. Chương 1 của ông có chứng minh bằng các adele, một từ khác để chỉ các phân bố [@stichtenoth2009]. Hartshorne suy ra định lý từ định lý đối ngẫu cho các bó trong Chương IV, Mục 1 [@hartshorne1977].
