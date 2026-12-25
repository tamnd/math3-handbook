---
title: "Dấu vân tay"
source: content/D12-algorithms/10-strings/02-str-rabin-karp.md
source_hash: "986592cb"
translator: agent
reviewed_by: ""
---

## Giá trị của một cửa sổ

Đọc các chữ cái như các số trong $\{0, \dots, \sigma - 1\}$, hoặc như các byte trong $\{0, \dots, 255\}$ như trong Go. Khi đó một từ $x$ có độ dài $m$ là một số trong cơ số $b$ với mỗi cơ số $b > \sigma$, cụ thể là $\sum_j x_j b^{m-1-j}$. Hai từ có độ dài $m$ bằng nhau khi và chỉ khi các số này bằng nhau. Các số này quá lớn để so sánh trong một bước, vì chúng có $m$ chữ số. Vì vậy ta rút gọn chúng theo modulo một số nguyên tố.

::: definition def:str-fingerprint (Dấu vân tay)
Cho $q$ là một số nguyên tố lớn hơn mọi chữ cái, và cho $b \in \{0, \dots, q - 1\}$. **Dấu vân tay** của một từ $x = x_0 \cdots x_{m-1}$ là
$$ h_b(x) = \Bigl(\sum_{j=0}^{m-1} x_j \, b^{m-1-j}\Bigr) \bmod q . $$
:::

::: lean def:str-fingerprint
:::

Các từ bằng nhau có dấu vân tay bằng nhau. Các từ khác nhau có thể có chung một dấu vân tay, và khi đó ta nói đến một lần khớp giả. Quy tắc Horner tính $h_b(x)$ với $m$ phép nhân và phép cộng modulo $q$, bằng $h \leftarrow (hb + x_j) \bmod q$ với $j = 0, \dots, m - 1$. Trên máy RAM theo từ với $q < 2^{31}$, mỗi bước là $O(1)$, vì tích của hai số dư vừa trong 64 bit.

Các cửa sổ $t[s:s+m]$ của văn bản chồng lên nhau, và dấu vân tay của một cửa sổ cho ngay dấu vân tay của cửa sổ tiếp theo. Đi từ $s$ tới $s + 1$ bỏ chữ cái $t_s$, có trọng số $b^{m-1}$, dịch phần còn lại một chỗ và thêm $t_{s+m}$:
$$ h_b(t[s+1:s+m+1]) = \bigl(b\,(h_b(t[s:s+m]) - t_s \, b^{m-1}) + t_{s+m}\bigr) \bmod q . $$
Đây là quy tắc trượt. Với $b^{m-1} \bmod q$ được tính một lần, mỗi bước tốn $O(1)$. @fig:str-rolling cho thấy quy tắc này trong cơ số 10 modulo 11.

::: figure fig:str-rolling {fig=d12-str-rolling width=0.9}
Các cửa sổ có độ dài 3 trong dãy chữ số 2718281828, trong cơ số 10 modulo 11. Giá trị của mỗi cửa sổ suy ra từ giá trị của cửa sổ trước theo quy tắc trượt, chẳng hạn $718 = 10(271 - 2 \cdot 100) + 8$. Mẫu 828 có dấu vân tay 3. Các cửa sổ tại độ dịch 3 và 7 là các lần xuất hiện, và cửa sổ 718 tại độ dịch 1 là một lần khớp giả.
:::

## Thuật toán Rabin-Karp

**Thuật toán Rabin-Karp** so sánh dấu vân tay của $p$ với dấu vân tay của mỗi cửa sổ. Chỉ khi chúng bằng nhau, nó mới so sánh các chữ cái.

::: algorithm alg:str-rabin-karp (So khớp Rabin-Karp)
Đầu vào: một văn bản $t$ có độ dài $n$, một mẫu $p$ có độ dài $m \le n$, một số nguyên tố $q$ và một cơ số $b$.

1. tính $h_p = h_b(p)$, $h = h_b(t[0:m])$ và $c = b^{m-1} \bmod q$
2. với $s = 0, 1, \dots, n - m$:
3. $\quad$ nếu $h = h_p$: so sánh $t[s:s+m]$ với $p$ từng chữ cái một, và báo $s$ nếu chúng bằng nhau
4. $\quad$ nếu $s < n - m$: đặt $h = (b(h - t_s c) + t_{s+m}) \bmod q$
:::

```go file=examples/D12/strings/rabinkarp.go region=rabin-karp
var hp, ht, top uint64 = 0, 0, 1 // top = b^(m-1) mod Mod
for j := 0; j < m; j++ {
    hp = (hp*b + uint64(p[j])) % Mod
    ht = (ht*b + uint64(t[j])) % Mod
    if j > 0 {
        top = top * b % Mod
    }
}
for s := 0; ; s++ {
    if ht == hp { // a candidate: check it
        if t[s:s+m] == p {
            occ = append(occ, s)
        } else {
            bad++
        }
    }
    if s+m == n {
        break
    }
    // roll the window: drop t[s], add t[s+m]
    ht = (ht + Mod - uint64(t[s])*top%Mod) % Mod
    ht = (ht*b + uint64(t[s+m])) % Mod
}
```

Hàm Go cộng `Mod` trước phép trừ, để số dư nằm trong miền không dấu. Đầu ra của nó luôn đúng, vì mỗi ứng viên đều được kiểm tra. Chỉ thời gian chạy phụ thuộc vào cơ số. Trường hợp xấu là một cơ số mà với nó nhiều cửa sổ có chung dấu vân tay với $p$. Chẳng hạn với $b = 1$, dấu vân tay là tổng các chữ cái, và mỗi cửa sổ là một hoán vị của $p$ đều là một lần khớp giả. Phép kiểm thử của gói Go chạy cơ số này, và đầu ra vẫn đúng.

## Một cơ số ngẫu nhiên

Chọn $b$ ngẫu nhiên đều từ $\{0, \dots, q - 1\}$. Định lý tiếp theo chặn xác suất để hai từ khác nhau có chung một dấu vân tay. Chứng minh dựa trên sự kiện rằng một đa thức khác không bậc $d$ trên một trường có nhiều nhất $d$ nghiệm. Các số nguyên modulo một số nguyên tố $q$ tạo thành một trường, vì mỗi số dư khác không đều có nghịch đảo (@prop:inverse-mod-n).

::: theorem thm:str-rabin-karp (Khớp giả là hiếm)
Cho $q$ là một số nguyên tố lớn hơn mọi chữ cái, và cho $b$ phân phối đều trên $\{0, \dots, q - 1\}$.

1. Với hai từ khác nhau $x$ và $y$ có độ dài $m$, xác suất để $h_b(x) = h_b(y)$ nhiều nhất là $(m - 1)/q$.
2. Số lần khớp giả kỳ vọng của @alg:str-rabin-karp nhiều nhất là $(n - m + 1)(m - 1)/q$, và số phép so sánh kỳ vọng của nó nhiều nhất là $m \cdot k + (n - m + 1)(m - 1)m/q$, trong đó $k$ là số lần xuất hiện.
:::

::: proof
Phần 1. Cho $D(z) = \sum_{j=0}^{m-1} (x_j - y_j) z^{m-1-j}$, một đa thức với các hệ số modulo $q$. Khi đó $h_b(x) - h_b(y) \equiv D(b) \pmod q$. Hai từ khác nhau tại một $j$ nào đó, và $0 < |x_j - y_j| < q$ vì các chữ cái nhỏ hơn $q$. Vậy $D$ không phải là đa thức không modulo $q$, và bậc của nó nhiều nhất là $m - 1$. Trên trường các số dư modulo $q$, một đa thức khác không bậc $d$ có nhiều nhất $d$ nghiệm: mỗi nghiệm $r$ tách ra một nhân tử $z - r$, và bậc giảm đi một. Vậy nhiều nhất $m - 1$ trong $q$ cơ số cho $h_b(x) = h_b(y)$.

Phần 2. Với mỗi độ dịch $s$ có $t[s:s+m] \ne p$, cho $X_s$ bằng 1 nếu các dấu vân tay trùng nhau và bằng 0 trong trường hợp ngược lại. Theo phần 1, $E[X_s] \le (m - 1)/q$. Số lần khớp giả là $\sum_s X_s$, và tính tuyến tính của kỳ vọng (@thm:linearity-expectation) cho cận thứ nhất. Mỗi lần xuất hiện và mỗi lần khớp giả tốn nhiều nhất $m$ phép so sánh, và các độ dịch khác không tốn phép nào.
:::

::: lean thm:str-rabin-karp
:::

Lấy $q = 2^{31} - 1$, một số nguyên tố, như trong Go. Với một văn bản có $10^6$ chữ cái và một mẫu có 100 chữ cái, số lần khớp giả kỳ vọng nhỏ hơn $10^6 \cdot 100 / 2^{31} < 0.05$. Vậy thời gian kỳ vọng là $O(n + m)$ cộng thêm $m$ cho mỗi lần xuất hiện. Trường hợp xấu nhất vẫn là $O(nm)$. Một lần khớp giả tốn $m$ phép so sánh, và cận chỉ đúng khi lấy trung bình trên cơ số, với mọi văn bản và mẫu cố định.

Thuật toán có hai dạng. Dạng ở trên kiểm tra mỗi ứng viên và luôn đúng; chỉ thời gian chạy của nó là ngẫu nhiên. Một dạng nhanh hơn báo mỗi ứng viên mà không kiểm tra. Thời gian chạy của nó là $O(n + m)$ trong mọi trường hợp, nhưng nó có thể báo một lần khớp giả, với xác suất nhỏ của định lý. Loại thuật toán ngẫu nhiên thứ nhất là một thuật toán Las Vegas, và loại thứ hai là một thuật toán Monte Carlo.

Dấu vân tay là một hàm băm trên các từ, như trong @sec:dst-chaining, với tính chất thêm là nó trượt được. Điều này làm nó hữu ích ở những chỗ các bộ so khớp khác khó dùng. Để tìm nhiều mẫu có cùng độ dài, đặt các dấu vân tay của chúng vào một bảng băm và tra dấu vân tay của mỗi cửa sổ. Dấu vân tay của các hàng của một mẫu hai chiều trượt theo cùng cách.

::: check chk:str-rabin-karp
1. Tính $h_{10}(\text{3141})$ modulo 7 bằng quy tắc Horner.
2. Trong cơ số 10 modulo 11, cửa sổ 182 có dấu vân tay 6. Tính dấu vân tay của cửa sổ tiếp theo 828 của @fig:str-rolling bằng quy tắc trượt.
3. Tại sao cận của @thm:str-rabin-karp vô dụng với một cơ số cố định $b$ mà đối thủ biết?
:::
