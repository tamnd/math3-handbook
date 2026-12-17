---
title: Ghi chú
source: content/G2-classical-geometry/12-erlangen/notes.md
source_hash: "c1135c27"
translator: agent
reviewed_by: ""
---

## Lịch sử

Arthur Cayley định nghĩa khoảng cách của hai điểm qua tỉ số kép của chúng với một cônic cố định, cái tuyệt đối, trong hồi ký thứ sáu của ông về các dạng (quantics) năm 1859 [@cayley1859]. Ông viết rằng "hình học mêtric là một phần của hình học mô tả", và ông thu được mêtric elliptic và mêtric Euclid theo cách này. Năm 1871 Felix Klein thấy rằng lấy một cônic thực làm cái tuyệt đối thì cho hình học của Lobachevsky và Bolyai, và từ đó dựng mô hình của @def:erl-klein-model [@klein1871].

Năm 1872 Klein, khi đó 23 tuổi, viết một chương trình để nhận chức ở khoa tại Erlangen [@klein1872]. Nó sắp xếp các hình học thời đó theo các nhóm của chúng. Trong các nhóm này có nhóm chính gồm các chuyển động và các phép đồng dạng, nhóm afin và nhóm xạ ảnh, nhóm các phép nghịch đảo, và các nhóm phép biến đổi tiếp xúc từ công trình của ông với Sophus Lie. Mellen Haskell dịch nó sang tiếng Anh năm 1893. Thomas Hawkins chỉ ra rằng chương trình ít được đọc trong hai mươi năm đầu, và việc dùng nhóm trong hình học nhờ ơn Lie và Poincaré nhiều như nhờ ơn Klein [@hawkins1984]. Nó chỉ trở nên nổi tiếng rộng rãi vào những năm 1890, với một lần in lại và các bản dịch sang nhiều thứ tiếng.

Élie Cartan chứng minh rằng mỗi ánh xạ trực giao là tích của các phép phản xạ trong các bài giảng của ông về spinor [@cartan1938]. Jean Dieudonné chứng minh cận $n$ cho các dạng trên mọi trường có đặc số khác $2$ [@dieudonne1948]. Emil Artin cho một chứng minh với mọi trường có đặc số khác $2$ trong Chương III của cuốn sách của ông [@artin1957]. William Thurston liệt kê tám hình học chiều ba năm 1982, và danh sách đó đưa chương trình của Klein vào tô pô [@thurston1982].

## Đi tiếp từ đây

Chương 11 cho mặt phẳng hyperbolic thêm hai mô hình, đĩa Poincaré và nửa mặt phẳng trên, với nhóm $\mathrm{PSL}_2(\mathbb{R})$ tác động bằng các ánh xạ Möbius. Theo ngôn ngữ của Klein, bốn mô hình là một hình học: các nhóm tác động theo cùng một cách. G3 thay nhóm bắc cầu bằng độ cong, và các không gian của chương này trở thành các mặt có độ cong không đổi $1$, $0$ và $-1$. Các nhóm $\mathrm{O}(B)$ và các phép phản xạ của chúng trở lại với các hệ nghiệm và các nhóm Coxeter, nơi một nhóm hữu hạn sinh bởi các phép phản xạ được đọc ra từ các góc giữa các gương của nó.

## Sách khác

Stillwell (2005) trình bày mặt phẳng, mặt cầu và mặt phẳng hyperbolic qua các nhóm đẳng cự của chúng, theo tinh thần của chương này [@stillwell2005]. Berger (1987) mở đầu bằng các tác động nhóm và trình bày mỗi hình học cùng với nhóm của nó, theo tinh thần của Klein [@berger1987]. Ratcliffe (2019) trình bày song song các không gian Euclid, cầu và hyperbolic ở mọi chiều trong các Chương 1 đến 3, cùng với các nhóm đẳng cự của chúng [@ratcliffe2019]. Cannon, Floyd, Kenyon và Parry (1997) trình bày mô hình Klein cùng với các ánh xạ sang các mô hình khác [@cannon1997].

Mathlib chứng minh định lý Cartan-Dieudonné cho một không gian tích trong thực hữu hạn chiều $F$ dưới tên `LinearIsometryEquiv.reflections_generate_dim`: mỗi phép đẳng cự tuyến tính là tích của nhiều nhất $\dim F$ phép phản xạ. Nó có song ánh của @thm:erl-homogeneous dưới tên `MulAction.orbitEquivQuotientStabilizer`, và các phép phản xạ qua một vectơ dưới tên `Module.reflection`. Nó chưa có mô hình Klein và chưa có khoảng cách Cayley-Klein [@mathlib2026].
