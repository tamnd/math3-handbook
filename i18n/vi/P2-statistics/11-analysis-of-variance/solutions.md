---
title: "Lời giải"
source: content/P2-statistics/11-analysis-of-variance/solutions.md
source_hash: "58053b90"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anova-one-way
1. $N = 20$, và mô hình có bốn tham số $\mu_1$, $\mu_2$, $\mu_3$ và $\sigma^2$.
2. $\hat\mu = \frac{40 + 72 + 150}{20} = 13.1$ và $\hat\alpha = (-3.1, -1.1, 1.9)$. Kiểm tra: $4(-3.1) + 6(-1.1) + 10(1.9) = 0$.
3. Không có nó, $\mu + c$ và $\alpha_i - c$ cho cùng các trung bình nhóm với mọi $c$, nên các tham số không được xác định bởi phân phối của dữ liệu.
:::

::: answer chk:anova-sums-of-squares
1. Trung bình chung là 7, $\operatorname{SSB} = 4(4 + 0 + 4) = 32$ và $\operatorname{SSW} = 3(2 + 3 + 1) = 18$. Khi đó $F = \frac{32/2}{18/9} = 8$.
2. Giữa các nhóm 3, trong nhóm 26, toàn phần 29.
3. Dưới giả thuyết đối, $\operatorname{MSB}$ có xu hướng lớn hơn $\sigma^2$, nên $F$ lớn là bằng chứng chống lại $H_0$. Một $F$ nhỏ phù hợp với $H_0$.
:::

::: answer chk:anova-expected
1. $\mathbb{E}[\operatorname{MSW}] = 9$ và $\mathbb{E}[\operatorname{MSB}] = 9 + \frac{6 \cdot 8}{2} = 33$.
2. $f = \frac{\sqrt{8/3}}{3} = 0.54$.
3. Định lý về kỳ vọng của các bình phương trung bình chỉ cần các sai số không tương quan có kỳ vọng 0 và phương sai $\sigma^2$. Phân phối của $F$ dưới giả thuyết không cần sai số có phân phối chuẩn.
:::

::: answer chk:anova-contrasts
1. Có, vì $1 + 1 - 2 = 0$. Có, vì $1 \cdot 1 + 1 \cdot (-1) + (-2) \cdot 0 = 0$.
2. $s\sqrt{\frac14 + \frac14} = \sqrt{2 \cdot \frac12} = 1$.
3. Hệ số $3.117$ của Scheffé lớn hơn hệ số $3.008$ của Bonferroni cho sáu cặp.
:::

::: answer chk:anova-two-way
1. $A$: 2, $B$: 3, $AB$: 6, sai số: $12(2 - 1) = 12$, toàn phần: 23.
2. Trung bình chung là 6.5, các trung bình hàng là 6 và 7, và các trung bình cột là 5.5 và 7.5. Vậy $\gamma_{11} = 5 - 6 - 5.5 + 6.5 = 0$: không có tương tác.
3. Với $n = 1$, sai số có $ab(n - 1) = 0$ bậc tự do, nên không có gì ước lượng $\sigma^2$ ngoài chính tương tác.
:::

::: answer chk:anova-blocks
1. Các cách xử lý 2, các khối 5, sai số 10.
2. $\frac{10 \cdot 1.58^2}{1.513} = 16.50$.
3. Khi các khối không khác nhau. Khi đó thiết kế mất $b - 1$ bậc tự do của sai số mà không được gì.
:::

::: answer chk:anova-assumptions
1. Quá dễ dãi: nhóm nhỏ có phương sai lớn, nên $\operatorname{MSW}$ quá nhỏ.
2. Dưới $H_0$ các đơn vị hoán đổi được, nên khi biết dữ liệu, mọi cách gán lại nhãn đều có khả năng như nhau. Kiểm định dùng phân phối này, không dùng một mô hình của các sai số.
3. Sự phụ thuộc giữa các đơn vị, chẳng hạn các thửa của một nhóm có chung một nguyên nhân.
:::

::: answer chk:anova-regression
1. $p_0 = 1$, $p_1 = 5$, và $F$ có $4$ và $25$ bậc tự do.
2. $\mu_2 - \mu_1$, hiệu so với nhóm tham chiếu 1.
3. $F = \frac{10/2}{40/20} = 2.5$.
:::

## Bài tập

::: solution exr:anova-table-from-summaries
Trung bình chung là $\frac{496 + 700 + 792}{30} = 66.27$. Khi đó $\operatorname{SSB} = 8(4.27)^2 + 10(3.73)^2 + 12(0.27)^2 = 285.9$ với 2 bậc tự do và $\operatorname{SSW} = 7 \cdot 50 + 9 \cdot 40 + 11 \cdot 45 = 1205$ với 27 bậc tự do. Các bình phương trung bình là $142.9$ và $44.63$, nên $F = 3.20$. Toàn phần là $1490.9$ với 29 bậc tự do.
:::

::: solution exr:anova-f-point
$F_{3,16,0.05} = 3.239$ và $F_{2,27,0.01} = 5.488$. Vì $F_{2,27,0.05} = 3.354 > 3.20$, kiểm định không bác bỏ ở mức 0.05 ($p = 0.056$).
:::

::: solution exr:anova-two-way-df
$A$: 3, $B$: 2, $AB$: 6, sai số: $12 \cdot 2 = 24$, toàn phần: 35. Thật vậy $3 + 2 + 6 + 24 = 35 = 36 - 1$.
:::

::: solution exr:anova-decomposition-hand
Trung bình chung là 4.4 và các trung bình nhóm là 2 và 6. $\operatorname{SST} = 3.4^2 + 1.4^2 + 0.4^2 + 1.6^2 + 3.6^2 = 29.2$, $\operatorname{SSB} = 2 \cdot 2.4^2 + 3 \cdot 1.6^2 = 19.2$ và $\operatorname{SSW} = 2 + 8 = 10$. Thật vậy $19.2 + 10 = 29.2$.
:::

::: solution exr:anova-f-equals-t2
$s_p^2 = \frac{10}{3}$, và sai số chuẩn của hiệu là $\sqrt{\frac{10}{3}(\frac12 + \frac13)} = \frac53$. Vậy $t = \frac{4}{5/3} = 2.4$. Ngoài ra $F = \frac{19.2/1}{10/3} = 5.76 = 2.4^2$.
:::

::: solution exr:anova-ems
$\mathbb{E}[\operatorname{MSW}] = 9$ và $\mathbb{E}[\operatorname{MSB}] = 9 + \frac{6 \cdot 8}{3} = 25$. Tỉ số là 2.78.
:::

::: solution exr:anova-contrast-interval
$\hat\psi = 26 - \frac{68}{3} = 3.33$ và $\sum_i \frac{c_i^2}{n_i} = \frac{3 \cdot \frac19 + 1}{5} = \frac{4}{15}$, nên sai số chuẩn là $\sqrt{3 \cdot \frac{4}{15}} = 0.894$. Khoảng $t$ là $3.33 \pm 2.120 \cdot 0.894 = (1.44, 5.23)$. Khoảng Scheffé là $3.33 \pm 3.117 \cdot 0.894 = (0.54, 6.12)$.
:::

::: solution exr:anova-paired-block
Các hiệu là $3, 4, 1, 4, 1$, với $\overline{d} = 2.6$ và $s_d^2 = 2.3$. Vậy $t = \frac{2.6}{\sqrt{2.3/5}} = 3.83$ và $t^2 = 14.70$. Bảng phân tích khối có $\operatorname{SS}_{\text{tr}} = 16.9$, $\operatorname{SS}_{\text{bl}} = 17.0$, $\operatorname{SSE} = 4.6$ với 4 bậc tự do và $\operatorname{SST} = 38.5$. Khi đó $F = \frac{16.9}{4.6/4} = 14.70$.
:::

::: solution exr:anova-unbalanced
Trung bình chung là 4, các trung bình hàng và các trung bình cột là 2.5 và 5.5, và các trung bình ô là 2, 4, 4, 6. $\operatorname{SST} = 6 \cdot 4 = 24$. $\operatorname{SSA} = \operatorname{SSB} = 8 \cdot 1.5^2 = 18$. Các tương tác là 1, 0, 0, $-1$, nên $\operatorname{SSAB} = 3 + 3 = 6$, và $\operatorname{SSE} = 0$. Các phần cộng lại bằng $42 \ne 24$. Hàng 1 chứa chủ yếu các đơn vị của cột 1, nên phần hàng và phần cột không trực giao.
:::

::: solution exr:anova-f-null-direct
Dưới $H_0$ mọi $\mu_i = \mu$. Các trung bình nhóm độc lập, nên các $W_i = \frac{\sqrt{n_i}(\overline{Y}_{i\cdot} - \mu)}{\sigma}$ độc lập có phân phối $\mathcal{N}(0, 1)$. Đặt $\mathbf{u} = (\sqrt{n_i/N})_i$, một vectơ đơn vị. Vì $\overline{Y} - \mu = \frac1N\sum_j n_j(\overline{Y}_{j\cdot} - \mu)$, ta được $\frac{\sqrt{n_i}(\overline{Y} - \mu)}{\sigma} = u_i(\mathbf{u}^{\mathsf T}\mathbf{W})$. Vậy $\frac{\operatorname{SSB}}{\sigma^2} = \lVert\mathbf{W} - (\mathbf{u}^{\mathsf T}\mathbf{W})\mathbf{u}\rVert^2$, bình phương khoảng cách từ $\mathbf{W}$ đến đường thẳng của $\mathbf{u}$, có phân phối $\chi^2(k - 1)$ theo @thm:sdist-projection-chi-squared. Trong nhóm $i$, @thm:sdist-normal-sample cho thấy $\frac{(n_i - 1)S_i^2}{\sigma^2}$ có phân phối $\chi^2(n_i - 1)$ và độc lập với $\overline{Y}_{i\cdot}$. Các nhóm độc lập, nên $\frac{\operatorname{SSW}}{\sigma^2}$ có phân phối $\chi^2(N - k)$ và độc lập với mọi trung bình nhóm, do đó độc lập với $\operatorname{SSB}$. Tỉ số có phân phối $F(k - 1, N - k)$.
:::

::: solution exr:anova-scheffe-f
Áp dụng bước Cauchy-Schwarz của chứng minh với $D_i = \overline{Y}_{i\cdot}$ thay cho $\overline{Y}_{i\cdot} - \mu_i$. Nó cho
$$ \max_c \frac{\hat\psi_c^2}{s^2\sum_i c_i^2/n_i} = \frac{\operatorname{SSB}}{\operatorname{MSW}} = (k - 1)F . $$
Khoảng Scheffé của $c$ không chứa 0 khi và chỉ khi $\hat\psi_c^2 > S^2 s^2\sum_i c_i^2/n_i$. Vậy có một khoảng không chứa 0 khi và chỉ khi $(k - 1)F > (k - 1)F_{k-1,N-k,\alpha}$, tức là kiểm định $F$ bác bỏ. Tương phản đó là điểm đạt cực đại $c_i = n_i(\overline{Y}_{i\cdot} - \overline{Y})$.
:::

::: solution exr:anova-two-way-proof
Mỗi phần $r$, $c$, $g$ không đổi trên các ô, và $e$ có tổng bằng 0 trong mỗi ô, nên $e$ trực giao với ba phần kia. Tiếp theo, $r \cdot c = n(\sum_i r_i)(\sum_j c_j) = 0$, $r \cdot g = n\sum_i r_i\sum_j g_{ij} = 0$ và $c \cdot g = n\sum_j c_j\sum_i g_{ij} = 0$, vì các hàng và các cột của $g$ có tổng bằng 0. Không gian hàng chứa các vectơ không đổi trên các hàng với tổng bằng 0: số chiều $a - 1$. Không gian cột có số chiều $b - 1$. Không gian tương tác chứa các mảng $a \times b$ có tổng hàng và tổng cột bằng không: số chiều $(a - 1)(b - 1)$. Không gian trong ô chứa các vectơ có tổng bằng 0 trong mỗi ô: số chiều $ab(n - 1)$. Bốn không gian trực giao với nhau và với $\mathbf{1}$, và các số chiều cộng lại bằng $abn - 1$. Vậy chúng sinh ra $\mathbf{1}^{\perp}$, và mỗi phần của $\mathbf{Y} - \overline{Y}\mathbf{1}$ là hình chiếu của nó lên không gian tương ứng.
:::

::: solution exr:anova-contrast-f
Trong chứng minh của @prop:anova-orthogonal-contrasts, $\operatorname{SS}_l$ là bình phương độ dài hình chiếu của $\mathbf{Y}$ lên đường thẳng của $\mathbf{v}_l$, và các đường thẳng này trực giao với nhau và nằm trong $L \subset V_T$. Dưới $H_0$, vectơ kỳ vọng là một bội của $\mathbf{1}$, trực giao với chúng và với $V_T^{\perp}$. Với $\mathbf{Z} = \frac{\mathbf{Y} - \boldsymbol\mu}{\sigma}$, @thm:sdist-projection-chi-squared cho thấy các $\frac{\operatorname{SS}_l}{\sigma^2}$ độc lập có phân phối $\chi^2(1)$, độc lập với $\frac{\operatorname{SSW}}{\sigma^2} \sim \chi^2(N - k)$. Vậy $\frac{\operatorname{SS}_l}{\operatorname{MSW}} \sim F(1, N - k)$. Với $k = 3$: $(1, -1, 0)$ và $(1, 1, -2)$.
:::

::: solution exr:anova-fisher-z
Ánh xạ $F \mapsto \frac12\log F$ là tăng, nên $\mathbb{P}(z > \frac12\log F_{m,n,\alpha}) = \mathbb{P}(F > F_{m,n,\alpha}) = \alpha$. Với Lan, $z = \frac12\log 9.44 = 1.12$, và điểm là $\frac12\log 3.239 = 0.59$. Phân phối của $z$ gần chuẩn hơn phân phối của $F$, và các điểm của nó thay đổi chậm theo số bậc tự do, nên một bảng ngắn kèm nội suy dùng được cho nhiều trường hợp [@fisher1925].
:::

::: solution exr:anova-scheffe-tukey
Với $k = 2$, $\max - \min = |Z_1 - Z_2| = \sqrt2|Z|$ với $Z \sim \mathcal{N}(0, 1)$, nên $\frac{q_{2,\nu,\alpha}}{\sqrt2} = t_{\nu,\alpha/2}$. Ngoài ra $\sqrt{F_{1,\nu,\alpha}} = t_{\nu,\alpha/2}$, vì $F(1, \nu)$ là phân phối của $T^2$. Với $k = 4$: $\frac{4.046}{\sqrt2} = 2.861$ so với $\sqrt{3 \cdot 3.239} = 3.117$, nên các khoảng Tukey ngắn hơn 8 phần trăm [@scheffe1953].
:::

::: solution exr:anova-tukey-gaps
Các trung bình đã sắp thứ tự là A 21, C 22, B 25, D 26, với các khoảng trống 1, 3 và 1. Không có khoảng trống nào vượt quá 3.13. Các cặp A và B, A và D, C và D chênh nhau hơn 3.13. Vậy A và C không cho thấy khác biệt, C và B cũng không, B và D cũng không: các tập chồng lên nhau, và các khoảng trống không chia các trung bình thành những nhóm tách rời [@tukey1949].
:::

::: hint exr:anova-compute
Chọn các hiệu ứng với $\sqrt{\frac1k\sum_i \alpha_i^2} = 0.25\sigma$, chẳng hạn $\sigma = 1$ và $0.25\frac{(-1.5, -0.5, 0.5, 1.5)}{\sqrt{1.25}}$. Lực dự kiến gần 0.21, 0.42, 0.61 và 0.84, nên $n = 50$ là giá trị đầu tiên. Hai giá trị đầu nằm giữa các điểm của @fig:anova-power tại $f = 0.2$ và $f = 0.3$.
:::
