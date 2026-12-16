---
title: Tóm tắt
source: content/D2-combinatorics/11-coefficient-asymptotics/summary.md
source_hash: "3c7f1ae3"
translator: agent
reviewed_by: ""
---

- Ta viết $a_n \sim b_n$ khi $a_n/b_n \to 1$. Phần lớn các số đếm có dạng $a_n \sim C K^n n^\beta$. Tốc độ tăng mũ $K$ là điểm giới hạn lớn nhất của $\lvert a_n \rvert^{1/n}$. Nếu các tỉ số $a_{n+1}/a_n$ dần tới $K$, thì các căn cũng vậy, và cách chúng tiến tới $K(1 + \beta/n)$ gợi ý $\beta$.
- Bán kính hội tụ của $\sum a_n z^n$ là $1/K$, và nó là khoảng cách từ 0 tới điểm kỳ dị gần nhất của $A(z)$ trong mặt phẳng phức. Với các hệ số không âm, điểm $z = R$ là một điểm kỳ dị (Vivanti và Pringsheim).
- Với một hàm hữu tỉ có một nghiệm trội $\rho$ với bội lớn nhất $m$ trên đường tròn của nó, $a_n \sim \frac{P(\rho)}{Q_1(\rho)(m - 1)!} n^{m-1}\rho^{-n}$. Nhiều nghiệm trội cho các dao động.
- Một hàm có một cực điểm đơn $\rho$ gần 0 nhất có $a_n = c\rho^{-n} + O(r^{-n})$, trong đó $r$ nhỏ hơn khoảng cách tới điểm kỳ dị tiếp theo. Các phân hoạch tập hợp có thứ tự thỏa mãn $a_n \sim n!/\bigl(2(\log 2)^{n+1}\bigr)$, và $D_n$ là số nguyên gần $n!/e$ nhất.
- Chặn điểm yên ngựa: $a_n \le A(r)/r^n$ với các hệ số không âm và mọi $r$. Giá trị $r$ tốt nhất là nghiệm của $rA'(r)/A(r) = n$. Nó cho $n! \ge (n/e)^n$, các chặn cho các số Bell, và $p(n) \le e^{\pi\sqrt{2n/3}}$.
- Phương pháp điểm yên ngựa: $a_n$ là một tích phân trên một đường tròn, và tại điểm yên ngựa hàm dưới dấu tích phân gần với một hàm Gauss, nên $a_n \sim A(r_n)/\bigl(r_n^n\sqrt{2\pi b(r_n)}\bigr)$ với $b(r) = r \, \frac{d}{dr}\frac{rA'(r)}{A(r)}$, dưới các điều kiện của Hayman. Nó cho công thức Stirling và tiệm cận của các số Bell và của các phép đối hợp.
- Thang chuẩn: $[z^n](1 - z)^{-\alpha} \sim n^{\alpha - 1}/\Gamma(\alpha)$. Một điểm kỳ dị căn bậc hai cho $n^{-3/2}$, theo định lý chuyển của Flajolet và Odlyzko. Vậy $C_n \sim 4^n/(\sqrt\pi n^{3/2})$, $M_n \sim \frac{3\sqrt3}{2\sqrt\pi} 3^n n^{-3/2}$, và các cây có gốc thỏa mãn $h_n \sim C\rho^{-n}n^{-3/2}$ với $1/\rho \approx 2.9558$.
- Các số phân hoạch thỏa mãn $2\sqrt n - 2\log n - 6 \le \log p(n) \le \pi\sqrt{2n/3}$, và $\log p(n) \sim \pi\sqrt{2n/3}$. Hardy và Ramanujan đã chứng minh $p(n) \sim e^{\pi\sqrt{2n/3}}/(4\sqrt3 n)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a_n \sim b_n$ | $a_n/b_n$ dần tới 1 khi $n \to \infty$ | @sec:acf-exponential-growth |
