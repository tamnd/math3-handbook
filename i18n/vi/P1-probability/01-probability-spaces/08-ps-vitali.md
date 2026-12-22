---
title: 'Vì sao không lấy mọi tập con: tập Vitali'
source: content/P1-probability/01-probability-spaces/08-ps-vitali.md
source_hash: "ab286c42"
translator: agent
reviewed_by: ""
---

Trong các mô hình hữu hạn và đếm được, mọi tập con của $\Omega$ đều là biến cố. Với xác suất đều trên $[0, 1]$, ta chỉ lấy các tập Borel. Sự thận trọng này có cần thiết không? Liệu ta có thể gán cho mọi tập con của $[0, 1)$ một xác suất, sao cho mỗi khoảng có xác suất bằng độ dài của nó và tính cộng tính đếm được vẫn đúng? Năm 1905, Giuseppe Vitali chỉ ra rằng điều đó không thể làm được [@vitali1905]. Mục này trình bày chứng minh của ông. Chứng minh dùng một công cụ của lý thuyết tập hợp là tiên đề chọn, và ngoài ra không dùng gì mới.

## Phép quay trên đường tròn

Hãy xem $[0, 1)$ như một đường tròn có độ dài 1, giống như với vòng quay ở @sec:ps-uniform-interval. Quay đường tròn đi một đoạn $r \in [0, 1)$ là chuyển điểm $x$ thành $x + r$ khi $x + r < 1$, và thành $x + r - 1$ khi $x + r \ge 1$. Với $A \subseteq [0, 1)$, ta viết $A_r$ cho tập các điểm của $A$ sau khi quay. Một xác suất công bằng không được thay đổi khi ta quay đường tròn: $\mathbb{P}(A_r) = \mathbb{P}(A)$.

Trên các tập Borel, xác suất đều vượt qua phép thử này. Với một khoảng $[c, d) \subseteq [0, 1)$, tập sau khi quay là một khoảng có cùng độ dài, hoặc là hai khoảng $[c + r, 1)$ và $[0, d + r - 1)$ có tổng độ dài bằng $d - c$. Vậy độ đo $A \mapsto \mathbb{P}(A_r)$ gán cho mỗi khoảng độ dài của nó. Theo tính duy nhất trong @thm:uniform-interval-exists, độ đo này chính là xác suất đều, nên $\mathbb{P}(A_r) = \mathbb{P}(A)$ với mọi tập Borel $A$.

## Các lớp theo modulo số hữu tỉ

Ta nói $x$ và $y$ trong $[0, 1)$ là tương đương khi $x - y$ là số hữu tỉ. Đây là một [[equivalence-relation|quan hệ tương đương]]: $x - x = 0$ là số hữu tỉ, $y - x = -(x - y)$, và tổng của hai số hữu tỉ là số hữu tỉ. [[equivalence-class|Lớp tương đương]] của $x$ là tập các điểm $x + q$ thuộc $[0, 1)$ với $q$ hữu tỉ. Mỗi lớp là đếm được, vì $\mathbb{Q}$ đếm được. Do đó có không đếm được lớp, vì $[0, 1)$ không đếm được và một hợp đếm được các tập đếm được là tập đếm được. Các lớp tạo thành một [[partition|phân hoạch]] của $[0, 1)$. @fig:ps-vitali vẽ một phần của ba lớp: lớp của $0$, tức là $\mathbb{Q} \cap [0, 1)$, lớp của $\sqrt2 - 1$ và lớp của $\pi - 3$.

::: figure fig:ps-vitali {fig=p1-vitali width=1.0}
Các lớp của $[0, 1)$ theo modulo số hữu tỉ. Ba hàng đầu vẽ một số điểm của ba lớp, lớp của $0$, của $\sqrt2 - 1$ và của $\pi - 3$, ứng với các số hữu tỉ có mẫu số không quá 6. Mỗi lớp trù mật trong $[0, 1)$. Hàng cuối vẽ các điểm của một tập Vitali $V$ trong ba lớp này: mỗi lớp một điểm, được vẽ to hơn ở các hàng phía trên.
:::

::: definition def:ps-vitali-set (Tập Vitali)
Một **tập Vitali** là một tập $V \subseteq [0, 1)$ chứa đúng một điểm của mỗi lớp: với mỗi $x \in [0, 1)$, có đúng một $v \in V$ với $x - v \in \mathbb{Q}$.
:::

::: lean def:ps-vitali-set
:::

Để có một tập Vitali, ta chọn cùng lúc một điểm từ mỗi lớp trong số không đếm được lớp. Tiên đề chọn nói rằng một cách chọn như vậy tồn tại. Không ai có thể viết ra một tập Vitali theo từng điểm, và đó là một dấu hiệu cho bản chất kỳ lạ của nó.

## Định lý

::: theorem thm:no-uniform-all-subsets (Không có xác suất công bằng trên mọi tập con)
Không tồn tại hàm $\mathbb{P}$ từ họ tất cả các tập con của $[0, 1)$ vào $[0, 1]$ có cả ba tính chất sau.

1. $\mathbb{P}([0, 1)) = 1$.
2. $\mathbb{P}$ cộng tính đếm được.
3. $\mathbb{P}(A_r) = \mathbb{P}(A)$ với mọi $A \subseteq [0, 1)$ và mọi $r \in [0, 1)$.
:::

::: proof
Giả sử tồn tại một hàm $\mathbb{P}$ như vậy, và cho $V$ là một tập Vitali. Cho $r_1, r_2, r_3, \ldots$ là một cách liệt kê các số hữu tỉ trong $[0, 1)$, không lặp lại. Ta chứng minh rằng các tập sau khi quay $V_{r_1}, V_{r_2}, \ldots$ đôi một rời nhau và hợp của chúng là $[0, 1)$.

Rời nhau. Cho $y \in V_r \cap V_s$ với các số hữu tỉ $r, s \in [0, 1)$. Khi đó $y = v + r - k = w + s - m$ với $v, w \in V$ và $k, m \in \{0, 1\}$ nào đó. Do đó $v - w = s - r + k - m$ là số hữu tỉ, và $v$, $w$ nằm trong cùng một lớp. Tập $V$ có đúng một điểm trong mỗi lớp, nên $v = w$. Suy ra $r - k = s - m$. Vì $r$ và $s$ nằm trong $[0, 1)$, hiệu $r - s = k - m$ nằm trong $(-1, 1)$ và là một số nguyên, nên nó bằng 0, và $r = s$.

Hợp. Cho $y \in [0, 1)$, và cho $v$ là điểm của $V$ nằm trong lớp của $y$. Khi đó $q = y - v$ là số hữu tỉ và nằm trong $(-1, 1)$. Nếu $q \ge 0$ thì $y = v + q$ với $q \in [0, 1)$, nên $y \in V_q$. Nếu $q < 0$ thì $y = v + (q + 1) - 1$ với $q + 1 \in [0, 1)$, nên $y \in V_{q + 1}$.

Bây giờ tính cộng tính đếm được và tính chất 3 cho
$$ 1 = \mathbb{P}([0, 1)) = \sum_{k=1}^{\infty} \mathbb{P}(V_{r_k}) = \sum_{k=1}^{\infty} \mathbb{P}(V) . $$
Nếu $\mathbb{P}(V) = 0$ thì tổng bằng 0. Nếu $\mathbb{P}(V) > 0$ thì tổng bằng vô cùng. Cả hai đều khác 1, nên không tồn tại hàm $\mathbb{P}$ như vậy.
:::

::: lean thm:no-uniform-all-subsets
:::

Trên các tập Borel, xác suất đều thỏa mãn các tính chất 1 đến 3. Vì vậy định lý cho thấy một tập Vitali không phải là tập Borel, và xác suất đều không thể mở rộng một cách công bằng cho mọi tập con của $[0, 1)$. Đó là lý do các tiên đề của @sec:ps-axioms nói đến một σ-đại số các biến cố, chứ không nói đến mọi tập con.

::: example ex:ps-vitali-where (Chứng minh dùng mỗi tiên đề ở đâu)
Chứng minh dùng tính cộng tính đếm được ở dòng cuối. Nếu ta chỉ đòi hỏi tính cộng tính hữu hạn, lập luận sẽ không còn đúng, vì tổng có vô hạn số hạng. Chứng minh dùng tiên đề chọn để có $V$. Không có tiên đề chọn, toán học không chứng minh được rằng tập Vitali tồn tại. Chứng minh cũng dùng tính chất 3 cho tập $V$, một tập không phải là tập Borel.
:::

Một phản ví dụ: tập $\mathbb{Q} \cap [0, 1)$ không phải là tập Vitali. Nó là trọn một lớp, nên nó có vô hạn điểm trong lớp đó và không có điểm nào trong các lớp khác. Trên @fig:ps-vitali, nó là hàng thứ nhất, trong khi một tập Vitali có một điểm trong mỗi hàng.

::: pitfall pit:ps-vitali-meaning (Không đo được không có nghĩa là có xác suất 0)
Một tập Vitali không có xác suất 0, và nó cũng không có bất kỳ xác suất nào khác: nó không phải là một biến cố. Trong thực hành, những tập như vậy không bao giờ xuất hiện, vì mọi tập mà ta mô tả được bằng các khoảng, các giới hạn và các phép toán đếm được đều là tập Borel. Bài học ở đây là về khung lý thuyết, không phải về tính toán: một mô hình phải nói rõ những tập nào là biến cố.
:::

::: check chk:ps-vitali
1. $\frac{1}{3}$ và $\frac{5}{6}$ có nằm trong cùng một lớp không? Còn $\sqrt2 - 1$ và $\sqrt2 - \frac54$ thì sao?
2. Trong chứng minh, ta dùng việc $V$ có nhiều nhất một điểm của mỗi lớp ở đâu, và dùng việc nó có ít nhất một điểm của mỗi lớp ở đâu?
3. Quay khoảng $[0.7, 0.9)$ đi một đoạn $r = 0.25$. Bạn được tập nào, và độ dài của nó bằng bao nhiêu?
:::
