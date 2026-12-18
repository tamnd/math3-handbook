---
title: Động lực ký hiệu
source: content/N10-dynamical-systems/08-symbolic-dynamics/index.md
source_hash: "e8580b90"
translator: agent
reviewed_by: ""
---

Xét ánh xạ logistic $f(x) = 4.5\, x (1 - x)$. Đỉnh của nó nằm ở độ cao $1.125$, phía trên hình vuông đơn vị, nên các điểm ở phần giữa của $[0, 1]$ rời khỏi khoảng sau một bước và không bao giờ quay lại. Những điểm nào ở lại trong $[0, 1]$ mãi mãi? @fig:symb-opening chỉ ra các điểm ở lại trong một, hai và ba bước. Chúng tạo thành $2$, $4$ và $8$ khoảng, và mỗi khoảng của hàng trên tách thành hai khoảng của hàng dưới. Hãy đặt tên cho mỗi khoảng bằng một từ gồm $0$ và $1$. Chữ thứ $k$ cho biết điểm thứ $k$ của quỹ đạo nằm trong khoảng trái hay khoảng phải của hàng đầu tiên. Các điểm ở lại mãi mãi tạo thành một tập Cantor, và mỗi điểm trong đó được đặt tên bằng một dãy vô hạn các số $0$ và $1$.

::: figure fig:symb-opening {fig=n10-symb-opening panels=1 width=0.8}
Ánh xạ logistic $f(x) = 4.5\, x (1 - x)$ và các điểm có quỹ đạo ở lại trong $[0, 1]$ trong một, hai và ba bước. Hàng đầu tiên có các khoảng $I_0 = [0, \frac13]$ và $I_1 = [\frac23, 1]$, hàng thứ ba có tám khoảng, mỗi khoảng được gắn nhãn bằng ba ký hiệu đầu tiên của hành trình của nó. Thứ tự $000, 001, 011, 010, 110, 111, 101, 100$ không phải là thứ tự của các số nhị phân, vì $f$ đảo hướng trên $I_1$.
:::

Tên của một điểm biến ánh xạ thành một quy tắc trên các dãy: tên của $f(x)$ là tên của $x$ sau khi xóa chữ đầu tiên. Quy tắc này, phép dịch, là chủ đề của chương. Các điểm tuần hoàn của nó có thể đếm được và các quỹ đạo của nó có thể viết ra được. Nó mô tả ánh xạ logistic ở trên, ánh xạ nhân đôi và ánh xạ lều của Chương 1, và ánh xạ con mèo của Chương 4. Hạn chế các dãy bằng một danh sách các cặp chữ được phép cho ta một dịch con kiểu hữu hạn, được mô tả bởi một ma trận gồm các số $0$ và $1$ và bởi đồ thị của nó. Các điểm tuần hoàn của nó được đếm bằng vết của các lũy thừa của ma trận. Số từ của nó tăng như các lũy thừa của nghiệm Perron (A2, @thm:man-perron-frobenius), và hàm zeta của nó là nghịch đảo của một định thức.

## Mục tiêu

Sau chương này bạn có thể:

- làm việc với không gian mêtric các dãy, các tập trụ của nó, và phép đồng phôi của nó với tập Cantor;
- chứng minh rằng phép dịch liên tục, đếm các điểm tuần hoàn của nó, và viết ra một quỹ đạo trù mật;
- mô tả một dịch con kiểu hữu hạn bằng một ma trận và một đồ thị, và đếm các từ và các điểm tuần hoàn của nó bằng các lũy thừa của ma trận;
- tìm tốc độ tăng của số từ từ nghiệm Perron, và quyết định tính bắc cầu và tính trộn từ ma trận;
- mã hóa ánh xạ logistic với $\mu > 4$ bằng các hành trình, và chứng minh rằng phép mã hóa là một phép liên hợp khi $\mu > 2 + \sqrt5$;
- dựng các phân hoạch Markov của các ánh xạ đơn điệu từng khúc và phép nửa liên hợp từ một dịch con;
- tính hàm zeta của một dịch con kiểu hữu hạn dưới dạng $1/\det(I - tA)$.

## Kiến thức cần có

Từ Chương 1 bạn cần các điểm tuần hoàn và số lượng của chúng (@def:orb-periodic-point, @lem:orb-prime-period, @eq:orb-divisor-sum), ánh xạ nhân đôi và ánh xạ lều (@eq:orb-doubling-binary, @prop:orb-doubling-periodic, @prop:orb-tent-logistic) và phép liên hợp (@def:orb-conjugacy). Từ N3 bạn cần tập Cantor (@def:cpt-cantor-set, @prop:cpt-cantor-digits, @thm:cpt-cantor-set) và các tích đếm được của các không gian compact (@thm:cpt-countable-product). Từ G1 bạn cần khối lập phương Cantor (@def:tych-cantor-cube, @thm:tych-cantor-cube), và từ A2 định lý Perron và Frobenius (@def:man-irreducible, @def:man-primitive, @thm:man-perron-frobenius).
