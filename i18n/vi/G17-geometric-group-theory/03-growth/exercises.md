---
title: "Bài tập"
source: content/G17-geometric-group-theory/03-growth/exercises.md
source_hash: "00085049"
translator: agent
reviewed_by: ""
---

::: exercise exr:grow-line-dihedral {level=1}
Tìm $b(n)$ cho $\mathbb{Z}$ với $S = \{ \pm 1 \}$ và cho tích tự do $\mathbb{Z}/2 * \mathbb{Z}/2$ với hai phần tử sinh cấp $2$ của nó.
:::

::: exercise exr:grow-free-times-z {level=1}
Tính $b(n)$ và tốc độ tăng trưởng của $F_2 \times \mathbb{Z}$ với các phần tử sinh $x^{\pm 1}, y^{\pm 1}, z^{\pm 1}$.
:::

::: exercise exr:grow-short-ball {level=1}
Chứng tỏ rằng một nhóm hữu hạn sinh có $b(n) \leq n$ với một $n \geq 1$ nào đó là hữu hạn.
:::

::: exercise exr:grow-harmonic-line {level=1}
Tìm mọi hàm điều hòa trên $\mathbb{Z}$ với $S = \{ \pm 1 \}$ và với $S = \{ \pm 1, \pm 2 \}$. Những hàm nào trong đó là Lipschitz?
:::

::: exercise exr:grow-z3-spheres {level=2}
Chứng tỏ rằng mặt cầu bán kính $n \geq 1$ trong $\mathbb{Z}^3$ có $4n^2 + 2$ phần tử, và $b(n) = \frac13 (2n + 1)(2n^2 + 2n + 3)$.
:::

::: exercise exr:grow-free-subgroup {level=2}
Cho $x, y \in G$ sao cho hai từ khác nhau theo $x$ và $y$, không có nghịch đảo, luôn biểu diễn hai phần tử khác nhau. Chứng tỏ rằng $G$ có tăng trưởng theo hàm mũ, và cho một cận dưới của $\omega$. Chứng tỏ rằng một nhóm hữu hạn sinh có một nhóm con tự do hạng $2$ thì có tăng trưởng theo hàm mũ.
:::

::: exercise exr:grow-bs {level=2}
Tìm $2^{n+1}$ phần tử khác nhau có độ dài không quá $2n + 2$ trong $BS(1, 2)$. Dùng các ánh xạ của @prop:wmet-bs-normal.
:::

::: exercise exr:grow-bounded-harmonic {level=2}
Chứng tỏ rằng một hàm điều hòa bị chặn $f$ trên $\mathbb{Z}^2$ là hàm hằng. Cho $M$ là cận trên đúng của $f(x + s) - f(x)$ với một $s \in S$ cố định. Lấy một giới hạn của các bản tịnh tiến của $f$ sao cho với giới hạn này, cận trên đúng đó là một giá trị đạt được.
:::

::: exercise exr:grow-one-sequence {level=3}
Cho $G$ là hữu hạn sinh, với $b(n) \leq Cn^d$ với vô hạn số $n$. Chứng tỏ rằng $G$ lũy linh ảo. Hãy xem lại chứng minh của @thm:grow-gromov và nói những bước nào thay đổi.
:::

::: exercise exr:grow-square-root {level=3}
Cho $\sigma$ thay các chữ cái $a, b, c, d$ của một từ bằng $aca, d, b, c$. Chứng tỏ rằng phần thứ hai của $\sigma(w)$ là $w$, và phần thứ nhất của nó nằm trong một nhóm có $8$ phần tử. Suy ra rằng $b(n)^2 \leq 64 \, b(4n + 4)$ với $\mathfrak{G}$, và $b(n) \geq 2^{c\sqrt n}$ với một $c > 0$ nào đó và mọi $n$ đủ lớn.
:::

::: exercise exr:grow-abac {level=3}
Tìm cấp của $abac$, $abad$ và $acad$ trong $\mathfrak{G}$ từ hai phần của chúng.
:::

::: exercise exr:grow-linear {level=4 source=wilkievandendries1984}
Cho $G$ là vô hạn, và cho $b(n) \leq Cn$ với một $n \geq 8C^2$ nào đó, trong đó $C \geq 1$. Không dùng giải tích, chứng tỏ rằng $G$ có một nhóm con cyclic vô hạn có chỉ số không quá $4C^2$. Trước hết, hãy tìm một từ vô hạn mà mọi đoạn hữu hạn của nó là từ ngắn nhất, và số các đoạn có một độ dài $k$ nào đó không quá $k$.
:::

::: exercise exr:grow-harmonic-dimension {level=2 compute=true}
Cho $\mathcal{H}_n$ là không gian các hàm trên $B(n)$ điều hòa tại các điểm của $B(n - 1)$, sai khác các hằng số. Cho $E_n(f)$ là tổng của $|f(xs) - f(x)|^2$ theo các cạnh của $B(n)$, chia cho $b(n)$. Số $\sum_{|x| \leq 2} (f(x) - f(1))^2$ có thể lớn đến đâu nếu $E_n(f) = 1$? Tìm ma trận đối xứng có các trị riêng trả lời câu hỏi này, và tính chúng cho $\mathbb{Z}^2$ và $H(\mathbb{Z})$ với $n = 3, 5, 9$. Chúng nói gì về các hàm Lipschitz điều hòa?
:::

::: exercise exr:grow-lean-submultiplicative {level=2 lean=true}
Chứng minh trong Lean: nếu $b \colon \mathbb{N} \to \mathbb{N}$ thỏa mãn $b(0) = 1$, $b(1) = 2k + 1$ và $b(m + n) \leq b(m) \, b(n)$ với mọi $m, n$, thì $b(n) \leq (2k + 1)^n$ với mọi $n$.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao một hình cầu trong nhóm Heisenberg có khoảng $n^4$ phần tử, mặc dù một ma trận có ba phần tử tự do. Đường đi nào dùng ít bước để thay đổi số ở góc nhiều?
2. Một dự án nhỏ: chọn năm từ có độ dài $10$ theo các chữ cái $a, b, c, d$. Dùng các phần, tìm bằng tay cấp của mỗi từ trong $\mathfrak{G}$, và so sánh công việc với các từ có và không có chữ cái $d$.
