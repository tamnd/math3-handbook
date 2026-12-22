---
title: "Ghi chú"
source: content/G7-algebraic-varieties/06-plane-curves/notes.md
source_hash: "f37a8c34"
translator: agent
reviewed_by: ""
---


## Lịch sử

Isaac Newton đã chia các đường bậc ba thực thành các loài trong một công trình mà ông xuất bản năm 1704 [@newton1704]. Ông cũng phát biểu rằng mọi đường bậc ba là một phép chiếu xuyên tâm của một đường có dạng $y^2 = ax^3 + bx^2 + cx + d$, điều này gần với @thm:pcrv-cubics. Gabriel Cramer nghiên cứu các điểm kỳ dị của các đường cong trong cuốn sách năm 1750 của ông. Ông đếm được rằng $\frac{1}{2}d(d + 3)$ điểm nói chung xác định một đường cong bậc $d$ [@cramer1750]. Leonhard Euler giải thích trong một bài báo in cùng năm vì sao chín điểm không nhất thiết xác định một đường bậc ba: các điều kiện có thể phụ thuộc lẫn nhau, như trong @ex:pcrv-grid [@euler1750].

Julius Plücker viết về các điểm kỳ dị, các điểm uốn và các tiếp tuyến kép của đường cong, cả trong cuốn sách năm 1839 của ông [@plucker1839]. Otto Hesse đưa ra định thức của các đạo hàm cấp hai năm 1844 [@hesse1844]. Axel Harnack chứng minh chặn trong @exr:pcrv-harnack năm 1876 và chứng tỏ rằng nó đạt được với mọi bậc [@harnack1876].

## Đi tiếp từ đây

Chương 7 định nghĩa số giao của hai đường cong tại một điểm, và chứng minh định lý Bézout. Khi đó một đường cong trơn bậc $d \ge 2$ có nhiều nhất $3d(d - 2)$ điểm uốn trong đặc số $0$. Chương 8 dùng cấp tại một điểm trơn cho các ước trên đường cong. Chương 9 nổ các điểm kỳ dị, và ở đó kiểu $A_n$ trở thành $A_{n - 2}$. Trong đặc số $2$ và $3$ một đường bậc ba trơn có phương trình dài hơn
$$ y^2z + a_1xyz + a_3yz^2 = x^3 + a_2x^2z + a_4xz^2 + a_6z^3 . $$

Tập T4 nghiên cứu các đường bậc ba với hệ số hữu tỉ, và dùng dạng chuẩn cho luật nhóm trên một đường bậc ba trơn. Trong Tập G6 một đường cong phức trơn là một mặt Riemann, và cấp tại một điểm là cấp của một hàm chỉnh hình. Với các nhánh của một điểm kỳ dị bất kỳ ta cần các chuỗi lũy thừa với số mũ phân số. Nếu $\operatorname{char} k = 0$ thì mọi nghiệm của một đa thức theo $y$ trên $k((x))$ nằm trong các trường $k((x^{1/n}))$. Đây là định lý Puiseux, và Tập G29 trình bày nó. Trong ngôn ngữ của các lược đồ, một đường cong có thành phần bội là lược đồ $\operatorname{Proj} k[x, y, z]/(F)$.

Trong Mathlib [@mathlib2026] `WeierstrassCurve` là một đường bậc ba cho bởi năm hệ số ở trên, và `WeierstrassCurve.Δ` là biệt thức của nó. Với $y^2 = x^3 + ax + b$ nó là $-16(4a^3 + 27b^2)$. Vị từ cho các vành của @thm:pcrv-dvr là `IsDiscreteValuationRing`.

## Sách khác

Fulton trình bày bội và các tiếp tuyến trong Chương 3 và các hệ tuyến tính trong Chương 5 [@fulton1969]. Cuốn sách của Brieskorn và Knörrer chỉ viết về các đường cong phẳng. Nó có nhiều hình và nhiều lịch sử, và chương cuối của nó nghiên cứu các điểm kỳ dị [@brieskornknorrer1986]. Reid bắt đầu với các đường conic và các đường bậc ba trong các Mục 1 và 2 [@reid1988]. Shafarevich bàn về các đường cong phẳng, các điểm kỳ dị và các tham số hóa hữu tỉ trong Chương I, Mục 1 [@shafarevich2013].
