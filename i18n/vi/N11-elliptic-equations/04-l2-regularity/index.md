---
title: "Tính chính quy trong L² bằng tỉ sai phân"
source: content/N11-elliptic-equations/04-l2-regularity/index.md
source_hash: "b76bed34"
translator: agent
reviewed_by: ""
---

Phương trình $-\Delta u = f$ nói một điều về tổng $\partial_{11} u + \dots + \partial_{nn} u$. Nó không nói gì về từng số hạng, và không nói gì về các đạo hàm hỗn hợp. Hàm $x^2 - y^2$ có Laplacian bằng $0$, mặc dù các đạo hàm cấp hai của nó không nhỏ. Hai đạo hàm cấp hai lớn không thể ẩn sau một tổng nhỏ hay sao?

Tại một điểm riêng lẻ thì có thể. Tính trung bình thì không. Với các hàm có giá compact, tích phân của $|D^2 u|^2$ bằng tích phân của $(\Delta u)^2$. Chỉ một con số tại mỗi điểm, theo nghĩa $L^2$, kiểm soát mọi đạo hàm cấp hai.

::: figure fig:edq-opening {fig=n11-edq-opening width=0.95}
Các đường mức với $u = (1 - x^2)^2 (1 - y^2)^2$ trong hình vuông $(-1, 1)^2$; các mức dương được vẽ bằng nét liền, các mức âm bằng nét đứt. Các mức là $\pm 0.7$, $\pm 2.1$, $\pm 3.5$ và cứ như thế trong cả bốn hình. (a) $\Delta u$, (b) $\partial_{11} u$, (c) $\partial_{12} u$, (d) $\partial_{22} u$. Các tích phân của bình phương là $53.50$, $20.81$, $5.94$ và $20.81$, và $53.50 = 20.81 + 2 \cdot 5.94 + 20.81$.
:::

Chương này biến đồng nhất thức đó thành một định lý về nghiệm yếu. Ta thay các đạo hàm cấp hai bằng các tỉ sai phân. Kết quả là tính chính quy: ở nơi dữ liệu trơn, nghiệm trơn. Tại các góc của biên, định lý không còn đúng, và ta tính chính xác nó sai như thế nào.

## Mục tiêu

Sau chương này bạn có thể:

- nhận ra một đạo hàm yếu trong $L^p$ từ các tỉ sai phân, với $1 < p < \infty$;
- chặn năng lượng của một nghiệm trong một hình cầu bằng độ lớn của nghiệm trong một hình cầu lớn hơn;
- chứng minh rằng một nghiệm yếu có hai đạo hàm trong $L^2$, ở bên trong và tới một biên trơn;
- lặp lại bước này, và thu được nghiệm trơn từ dữ liệu trơn;
- dựa vào góc tại một đỉnh, dự đoán nghiệm kỳ dị đến mức nào ở đó;
- chứng minh sự hội tụ cấp hai của phần tử hữu hạn tuyến tính trong $L^2$, và khôi phục cấp này tại một góc.

## Kiến thức cần có

Từ Chương 1: phép xấp xỉ (@prop:esb-local-approximation), phép đổi biến (@prop:esb-change), vết và hạt nhân của toán tử vết (@thm:esb-trace-kernel). Từ Chương 2: định lý nhúng (@thm:esm-embedding). Từ Chương 3: nghiệm yếu (@def:ewk-weak-solution), sự tồn tại của chúng (@thm:ewk-existence) và phần tử hữu hạn (@thm:ewk-fem). Từ N7: đối ngẫu của $L^p$ (@thm:refl-lp-dual), và giới hạn yếu của dãy con (@thm:wtop-reflexive-ball).

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $V \Subset U$ có nghĩa là $\bar V$ là một tập con compact của $U$. Ta ký hiệu $\lVert \cdot \rVert$ là chuẩn của $L^2(U)$, $D^2 u$ là ma trận các đạo hàm cấp hai, và $|D^2 u|^2 = \sum_{i,j} (\partial_{ij} u)^2$. $L$ là toán tử @eq:ewk-operator với các hệ số $A$, $b$, $c$, eliptic đều với các cận $a_0$ và $a_1$.
