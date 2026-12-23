---
title: "Một quỹ đạo mà máy tính tính sai"
source: content/N16-ergodic-theory/01-measure-preserving/01-mps-opening.md
source_hash: "8681e6ef"
translator: agent
reviewed_by: ""
---

[[doubling-map|Ánh xạ nhân đôi]] là $Tx = 2x \bmod 1$ trên $[0, 1)$: nó nhân đôi $x$ và bỏ phần nguyên.

::: example ex:mps-tenth (Hai quỹ đạo của 0.1)
Các phân số cho quỹ đạo chính xác của $\frac{1}{10}$. Đó là $\frac{1}{10}, \frac15, \frac25, \frac45, \frac35$, và $T \frac35 = \frac15$. Từ điểm thứ hai trở đi nó có chu kỳ $4$.

Một máy tính lưu $0.1$ thành số gần nó nhất có phần định trị gồm $53$ bit. Số này là $a / 2^{55}$ với số lẻ $a = 3602879701896397$. Các bước của chương trình không hề mắc sai số nào: một phép nhân đôi làm thay đổi số mũ, và phép trừ đi $1$ là chính xác. Vậy chương trình tính quỹ đạo chính xác của $a / 2^{55}$. Sau $n$ bước, điểm là $(2^n a \bmod 2^{55}) / 2^{55}$, và số này bằng $0$ khi và chỉ khi $n \ge 55$.
:::

Mỗi số dấu phẩy động trong $[0, 1)$ có dạng $a / 2^k$. Vậy mọi quỹ đạo của chương trình này đều kết thúc tại $0$, và một bức tranh của quỹ đạo chỉ cho thấy đoạn đầu.

Không quỹ đạo nào trong hai quỹ đạo cho thấy hầu hết các điểm làm gì. Một điểm có quỹ đạo tới $0$ thì có dạng $a / 2^k$. Một điểm có quỹ đạo trở thành tuần hoàn là số hữu tỉ, vì $2^{n+p} x - 2^n x$ là số nguyên với $n$ nào đó và $p \ge 1$ nào đó. Các điểm này tạo thành một tập đếm được, và tập đó có độ đo $0$. Chương 3 chứng minh rằng quỹ đạo của hầu mọi điểm ghé thăm mỗi khoảng với tần suất bằng độ dài của khoảng đó.

## Cái gì không đổi

Hãy lấy nhiều điểm trải đều trên $[0, 1)$ và áp dụng $T$ cho tất cả các điểm đó. Những điểm nào đi tới $[a, b)$? Chúng đến từ hai khoảng có độ dài bằng một nửa (@fig:mps-preimage):
$$ T^{-1}[a, b) = \left[\tfrac{a}{2}, \tfrac{b}{2}\right) \cup \left[\tfrac{a + 1}{2}, \tfrac{b + 1}{2}\right) , \qquad m(T^{-1}[a, b)) = 2 \cdot \tfrac{b - a}{2} = b - a . $$ {#eq:mps-preimage}
Vậy tỉ lệ các điểm nằm trong $[a, b)$ là như nhau sau mỗi bước. Từng điểm riêng lẻ di chuyển mà không theo quy tắc nào nhìn thấy được, nhưng phân bố của một đám điểm thì không đổi.

::: figure fig:mps-preimage {fig=n16-mps-preimage width=0.8}
Ánh xạ nhân đôi và khoảng $J = [0.3, 0.7)$ trên trục đứng. Nghịch ảnh của khoảng này là hợp của $[0.15, 0.35)$ và $[0.65, 0.85)$. Mỗi phần có độ dài bằng một nửa độ dài của $J$.
:::

::: pitfall pit:mps-images (Nghịch ảnh, không phải ảnh)
Hãy kiểm tra nghịch ảnh chứ không phải ảnh. Ảnh của $[0, \frac12)$ qua $T$ là $[0, 1)$, nên $T$ không bảo toàn độ dài của ảnh. Nghịch ảnh là các tập phù hợp vì hai lý do. Chúng đếm các điểm đi tới, và chúng tương thích với phần bù và hợp. Nếu $T$ là đơn ánh và ánh xạ ngược của nó đo được, hai phép kiểm tra cho cùng một kết quả.
:::

::: check chk:mps-opening
1. Tìm các quỹ đạo của $\frac17$ và của $\frac{1}{12}$ dưới ánh xạ nhân đôi.
2. Cho $x = a / 2^k$ với $a$ lẻ và $0 < a < 2^k$. Sau bao nhiêu bước thì quỹ đạo ở tại $0$?
3. Cho $J = [\frac14, \frac12)$. Tìm $T^{-1}J$ và $TJ$, cùng độ dài của chúng.
:::
