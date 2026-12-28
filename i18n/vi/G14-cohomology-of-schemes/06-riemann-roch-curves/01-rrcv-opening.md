---
title: "Các hàm có một cực điểm"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/01-rrcv-opening.md
source_hash: "63220370"
translator: agent
reviewed_by: ""
---

## Một đường cong và các hàm trên nó

Cho $k$ là một trường có đặc số khác $2$ và khác $5$. Đường cong afin $U$ với phương trình $y^2 = x^5 + 1$ là trơn: một điểm mà tại đó $2y$ và $5x^4$ đều bằng $0$ có $x = y = 0$, và điểm này không nằm trên $U$. Với $x$ lớn, ta dùng các tọa độ $u = 1/x$ và $w = y/x^3$. Phương trình trở thành
$$ w^2 = u + u^6 . $$ {#eq:rrcv-second-chart}
Đường cong afin $V$ này cũng trơn. Thật vậy, nếu $2w = 0$ và $1 + 6u^5 = 0$ thì $u \neq 0$, nên theo phương trình ta có $u^5 = -1$, và điều này cho ta $-5 = 0$. Ta dán $U$ và $V$ dọc theo tập các điểm có $x$ khác $0$, và gọi kết quả là $C$. Có đúng một điểm của $C$ không thuộc $U$. Đó là điểm $P$ với $u = w = 0$.

Hàm $x$ cho ta một cấu xạ $C \to \mathbb{P}^1_k$. Các hàm trên $U$ có cơ sở $1, y$ trên $k[x]$, và các hàm trên $V$ có cơ sở $1, w$ trên $k[u]$. Vậy cấu xạ này là hữu hạn, và $C$ là xạ ảnh (@prop:sfin-ample-finite, @thm:lbd-ample).

*Cấp tại $P$.* Hàm $1 + u^5$ khác $0$ tại $P$, và $u(1 + u^5) = w^2$. Vậy $w$ sinh ra iđêan tối đại của vành địa phương $\mathcal{O}_{C, P}$, và $u$ có một không điểm cấp $2$ tại $P$. Do đó $x = u^{-1}$ có một cực điểm cấp $2$, và $y = wu^{-3}$ có một cực điểm cấp $6 - 1 = 5$.

Đặt $L(nP) = H^0(C, \mathcal{O}_C(nP))$. Các phần tử của không gian này là các hàm chính quy trên $U$ và có tại $P$ một cực điểm cấp nhiều nhất là $n$. Mỗi hàm trên $U$ là một tổ hợp tuyến tính, theo một cách duy nhất, của các hàm $x^i$ và $x^iy$ với $i \geq 0$. Các hàm này có cực điểm cấp $2i$ và $5 + 2i$, và các số đó đôi một khác nhau. Vậy cấp cực điểm của một tổ hợp là cấp cực điểm lớn nhất xuất hiện trong tổ hợp ấy. Bây giờ ta có thể đọc ra các số chiều (@fig:rrcv-gaps).

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hàm mới | $1$ | không có | $x$ | không có | $x^2$ | $y$ | $x^3$ |
| $\dim L(nP)$ | 1 | 1 | 2 | 2 | 3 | 4 | 5 |
| $n - 1$ | $-1$ | 0 | 1 | 2 | 3 | 4 | 5 |

Không có hàm nào có một cực điểm cấp $1$ hoặc cấp $3$ tại $P$ mà không có cực điểm nào khác. Hai số này là các *khoảng trống* tại $P$. Từ $n = 3$ trở đi, số chiều là $n - 1$, và với $n$ nhỏ hơn, số chiều lớn hơn $n - 1$. Hiệu của hai số ấy là gì?

## Cái gì còn thiếu

Các tập $U$ và $V$ là afin, và $U \cap V$ cũng vậy. Theo @thm:cech-compare, nhóm $H^1(C, \mathcal{O}_C(nP))$ gồm các hàm trên $U \cap V$ modulo các lát cắt trên $U$ và trên $V$. Các hàm trên $U \cap V$ có cơ sở $x^i, x^iy$ với $i \in \mathbb{Z}$. Các lát cắt trên $U$ là các tổ hợp của những hàm cơ sở có $i \geq 0$. Các lát cắt của $\mathcal{O}_C(nP)$ trên $V$ là các tổ hợp của những hàm cơ sở có tại $P$ một cực điểm cấp nhiều nhất là $n$. Với $n \geq 0$, mỗi $x^i$ thuộc một trong hai tập này. Các hàm $x^iy$ không thuộc tập nào có $i < 0$ và $5 + 2i > n$. Vậy chúng nằm trong số các hàm
$$ \frac{y}{x} \quad \text{với cực điểm cấp } 3 , \qquad \frac{y}{x^2} \quad \text{với cực điểm cấp } 1 . $$ {#eq:rrcv-missing}
Các cấp cực điểm còn thiếu chính là các khoảng trống. Với $n \geq 0$, số chiều $h^1(\mathcal{O}_C(nP))$ là số các khoảng trống lớn hơn $n$, tức là $2, 1, 1, 0, 0, \dots$ với $n = 0, 1, 2, 3, 4, \dots$. Nói riêng, $h^1(\mathcal{O}_C) = 2$. Hãy so sánh với bảng: trong mỗi cột ta có
$$ h^0(\mathcal{O}_C(nP)) - h^1(\mathcal{O}_C(nP)) = n + 1 - 2 . $$ {#eq:rrcv-opening-euler}
Mỗi số trong hai số này đều có bước nhảy, còn hiệu của chúng thì không.

*Cùng các số ấy từ các dạng vi phân.* Trên $U$ ta có $2y\,dy = 5x^4\,dx$. Vậy dạng $\eta = dx/y$ không có cực điểm và không có không điểm trên $U$. Tại $P$, hàm $x$ bằng $w^{-2}$ nhân với một phần tử khả nghịch, và $2 \neq 0$ trong $k$. Vậy $dx$ có một cực điểm cấp $3$ tại $P$, và $\eta$ có một không điểm cấp $5 - 3 = 2$. Một dạng chính quy trên toàn bộ $C$ có dạng $a\eta$, trong đó $a$ chính quy trên $U$ và có tại $P$ một cực điểm cấp nhiều nhất là $2$. Vậy không gian các dạng này có cơ sở
$$ \frac{dx}{y} , \qquad \frac{x\,dx}{y} , $$ {#eq:rrcv-opening-forms}
với các không điểm cấp $2$ và $0$ tại $P$. Không gian các dạng chính quy có tại $P$ một không điểm cấp ít nhất là $n$ có số chiều $2, 1, 1, 0$ với $n = 0, 1, 2, 3$. Đây lại là $h^1(\mathcal{O}_C(nP))$, đúng như tính đối ngẫu khẳng định (@thm:sdua-residues).

## Một điểm kỳ dị

Bây giờ hãy lấy đường cong $y^2 = x^5$ với mảnh thứ hai như trước, nay có phương trình $w^2 = u$. Các hàm trên phần afin vẫn là các tổ hợp của các $x^i$ và các $x^iy$ với $i \geq 0$, và tại điểm $P$ ở vô cực, chúng có các cấp cực điểm như trước. Vậy cả bảng vẫn như cũ, và $h^1(\mathcal{O}) = 2$.

Nhưng đường cong này thật ra là một đường thẳng trá hình. Đặt $t = y/x^2$. Khi đó $x = t^2$ và $y = t^5$, và đường cong là ảnh của $\mathbb{P}^1$. Trên $\mathbb{P}^1$ không có khoảng trống nào, vì $t^n$ có một cực điểm cấp $n$. Điểm kỳ dị ở gốc tọa độ làm mất hai hàm: $t$ và $t^3$ chính quy trên đường thẳng, nhưng không thuộc $k[t^2, t^5]$.

Vậy ta phải trả lời các câu hỏi sau.

- Số nào thay thế cho $n$ đối với một phân thớ đường trên một đường cong bất kỳ (Mục 6.2)?
- Vì sao hiệu $h^0 - h^1$ chỉ phụ thuộc vào số này, và $h^1$ là gì (Mục 6.3)?
- Một điểm kỳ dị làm mất bao nhiêu, và các dạng vi phân tại đó trông như thế nào (Mục 6.5)?
- Số $h^0$ có thể lớn đến đâu khi $h^1$ khác $0$ (Mục 6.7)?

::: check chk:rrcv-opening

1. Nêu một cơ sở của $L(8P)$ trên đường cong $y^2 = x^5 + 1$.
2. Cho $y^2 = x^7 + 1$, với đặc số khác $2$ và khác $7$. Các khoảng trống tại điểm ở vô cực là những số nào?
3. Lập luận cho $y^2 = x^5 + 1$ sai ở chỗ nào trong đặc số $5$?
:::
