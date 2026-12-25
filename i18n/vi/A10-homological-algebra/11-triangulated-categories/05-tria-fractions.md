---
title: "Nghịch đảo các cấu xạ"
source: content/A10-homological-algebra/11-triangulated-categories/05-tria-fractions.md
source_hash: "4a3bf34f"
translator: agent
reviewed_by: ""
---

## Địa phương hóa của một phạm trù

Một vành $R$ có các phân thức với mẫu số trong một tập $S$. Một phạm trù cũng có chúng, với một lớp các cấu xạ làm mẫu số.

::: definition def:tria-localization (Địa phương hóa của một phạm trù)
Cho $S$ là một lớp các cấu xạ của một phạm trù $\mathcal{C}$. Một **địa phương hóa của một phạm trù** $\mathcal{C}$ tại $S$ là một hàm tử $Q\colon \mathcal{C} \to \mathcal{C}[S^{-1}]$ gửi mỗi $s \in S$ đến một đẳng cấu, và có tính phổ dụng. Điều này nghĩa là mọi hàm tử $F$ trên $\mathcal{C}$ có tính chất này là $\bar{F}Q$ với đúng một hàm tử $\bar{F}$.
:::

::: lean def:tria-localization
:::

Một cấu xạ của $\mathcal{C}[S^{-1}]$ là một chuỗi các cấu xạ và các nghịch đảo, chẳng hạn $f_1 s_1^{-1} f_2 s_2^{-1}$. Nói chung, khó thấy được khi nào hai chuỗi bằng nhau. Ba điều kiện làm cho một mẫu số là đủ.

::: definition def:tria-calculus (Phép tính phân thức)
Lớp $S$ có một **phép tính phân thức** nếu ba điều kiện sau đúng.

- **F1.** $S$ chứa các cấu xạ đồng nhất, và nó đóng dưới phép hợp thành.
- **F2.** Với $f\colon X \to Y$ và $s\colon Y' \to Y$ trong $S$, có $t\colon X' \to X$ trong $S$ và $f'\colon X' \to Y'$ với $sf' = ft$.
- **F3.** Nếu $sf = sg$ với $s \in S$, thì $ft = gt$ với một $t \in S$ nào đó.
:::

::: lean def:tria-calculus
:::

F2 đổi $s^{-1}f$ thành $f't^{-1}$ (@fig:tria-ore). Một *mái* từ $X$ đến $Y$ là một cặp
$$ X \xleftarrow{\ s\ } X' \xrightarrow{\ f\ } Y, \qquad s \in S , $$
viết là $(s, f)$, và nó thay cho $fs^{-1}$. Hai mái $(s, f)$ và $(t, g)$ từ $X$ đến $Y$ là *tương đương* nếu có $a$ và $b$ với $sa = tb \in S$ và $fa = gb$ (@fig:tria-roof). Các cấu xạ $a$ và $b$ không cần nằm trong $S$. Nói riêng, $(s, f)$ tương đương với $(sa, fa)$ khi $sa \in S$. Chúng ta giả sử rằng các lớp tương đương của các mái từ $X$ đến $Y$ lập thành một tập.

::: figure fig:tria-ore {fig=a10-tria-ore width=0.8}
Điều kiện F2. Bên trái: $f$ và $s$ đã cho, và điều kiện cho các mũi tên nét đứt $t$ và $f'$. Các mũi tên của $S$ có màu. Bên phải: các số nguyên làm cấu xạ. Với $f = 4$ và $s = 6$, ta có thể lấy $t = 3$ và $f' = 2$, vì $4 \cdot 3 = 6 \cdot 2$.
:::

::: figure fig:tria-roof {fig=a10-tria-roof width=0.85}
Hai mái tương đương từ $X$ đến $Y$. Các mũi tên $a$ và $b$ đi từ một vật chung. Đường đi $sa = tb$ đến $X$ nằm trong $S$, và hai đường đi đến $Y$ trùng nhau.
:::

::: theorem thm:tria-fractions (Các cấu xạ là các mái)
Cho $S$ có một phép tính phân thức trong $\mathcal{C}$.

1. Các lớp tương đương của các mái là các cấu xạ của một phạm trù $\mathcal{C}[S^{-1}]$ có các vật của $\mathcal{C}$. Hàm tử $Q(f) = (1, f)$ là một địa phương hóa của $\mathcal{C}$ tại $S$, và $(s, f) = Q(f)Q(s)^{-1}$.
2. $Q(f) = Q(g)$ đúng khi $ft = gt$ với một $t \in S$ nào đó.
3. Nếu $\mathcal{C}$ là cộng tính, thì $\mathcal{C}[S^{-1}]$ và $Q$ cũng vậy.
:::

::: proof
*Tính tương đương.* Cho $sa = tb \in S$, $fa = gb$, và $tb' = rc \in S$, $gb' = hc$, với ba mái $(s, f)$, $(t, g)$, $(r, h)$. F2 cho $tb$ và $tb'$ cho $p \in S$ và $q$ với $tbp = tb'q$. Theo F3, có một $m \in S$ với $bpm = b'qm$. Khi đó $s(apm) = tbpm = tb'qm = r(cqm)$ nằm trong $S$, vì $sa$, $p$ và $m$ nằm trong $S$. Ta cũng có $fapm = gbpm = gb'qm = hcqm$.

*Phép hợp thành.* Cho $(s, f)$ là một mái từ $X$ đến $Y$ với nguồn $A$, và $(t, g)$ là một mái từ $Y$ đến $Z$ với nguồn $B$. Một *cách bổ sung* là một cặp $x\colon D \to A$, $f'\colon D \to B$ với $sx \in S$ và $fx = tf'$. Theo F2, có một cách bổ sung với $x \in S$. Hợp thành là lớp của mái $(sx, gf')$.

Hai cách bổ sung $(x, f')$ và $(y, f'')$ cho cùng một lớp. Theo F2 và F3, như trước, có $p, m \in S$ và $q$ với $xpm = yqm$. Khi đó $tf'pm = fxpm = fyqm = tf''qm$. Theo F3, có một $n \in S$ với $f'pmn = f''qmn$. Vậy $pmn$ và $qmn$ chỉ ra sự tương đương của $(sx, gf')$ và $(sy, gf'')$.

Lớp của hợp thành không phụ thuộc vào các mái. Chỉ cần thay $(s, f)$ bằng $(sa, fa)$, hoặc $(t, g)$ bằng $(tb, gb)$. Một cách bổ sung $(x, f')$ cho $(sa, fa)$ cho cách bổ sung $(ax, f')$ cho $(s, f)$, với cùng hợp thành. Một cách bổ sung $(x, f')$ cho $(tb, gb)$ cho $(x, bf')$ cho $(t, g)$, với cùng hợp thành.

Với ba mái có các nguồn $A$, $B$ và $C$, lấy các cách bổ sung $D \to A$, $D \to B$ của hai mái đầu và $E \to B$, $E \to C$ của hai mái cuối, với $D \to A$ và $E \to B$ trong $S$. Bổ sung $D \to B \leftarrow E$ thành $D \leftarrow H \to E$ với $H \to D$ trong $S$. Cả hai hợp thành là lớp của mái với nguồn $H$. Vậy phép hợp thành có tính kết hợp, và các $(1, 1)$ là các cấu xạ đồng nhất.

*Tính chất phổ dụng.* $Q$ là một hàm tử. Với $s \in S$, mái $(s, 1)$ là nghịch đảo của $Q(s)$: một hợp thành là $(s, s) \sim (1, 1)$, và hợp thành kia là $(1, 1)$. Hợp thành của $(s, 1)$ và $(1, f)$ là $(s, f)$. Cho $F$ gửi $S$ đến các đẳng cấu. Ta phải đặt $\bar{F}(s, f) = F(f)F(s)^{-1}$. Nếu $sa \in S$, thì $F(a)$ khả nghịch, nên $\bar{F}(sa, fa) = \bar{F}(s, f)$. Với một cách bổ sung, $F(x)$ khả nghịch và $F(t)F(f') = F(f)F(x)$. Vậy
$$ \bar{F}(t, g)\bar{F}(s, f) = F(g)F(t)^{-1}F(f)F(s)^{-1} = F(gf')F(sx)^{-1} , $$
và $\bar{F}$ là một hàm tử.

*Phần 2.* Một sự tương đương của $(1, f)$ và $(1, g)$ là một cặp $a = b \in S$ với $fa = gb$.

*Phần 3.* Theo F2, hai mái từ $X$ đến $Y$ tương đương với các mái $(r, f)$ và $(r, g)$ có cùng một mẫu số. Tổng của chúng là $(r, f + g)$. Cho $(r', f')$ và $(r', g')$ là một cách chọn khác, với $rc = r'c' \in S$. Khi đó $Q(fc) = Q(f'c')$ và $Q(gc) = Q(g'c')$. Theo phần 2, có một $m \in S$ với $fcm = f'c'm$ và $gcm = g'c'm$, và $(r, f + g) \sim (r', f' + g')$. Phép hợp thành là song tuyến tính: các mái mà ta cộng có một mẫu số chung, và $f \mapsto fc$ và $f \mapsto gf$ là cộng tính trong $\mathcal{C}$. Vậy $Q$ là cộng tính. Nó giữ vật không và các phương trình của một song tích.
:::

::: lean thm:tria-fractions
:::

Các điều kiện ở đây dành cho các mẫu số ở bên phải, như trong $fs^{-1}$. Các điều kiện với mọi mũi tên đảo chiều cho các phân thức $s^{-1}f$, và nếu cả hai bộ điều kiện đúng, thì hai phạm trù là cùng một địa phương hóa.

::: check chk:tria-fractions
1. Cho $\mathcal{C}$ có một vật với vành tự đồng cấu $\mathbb{Z}$, và cho $S = \mathbb{Z} \setminus \{0\}$. $\mathcal{C}[S^{-1}]$ là gì?
2. Cho $0 \in S$, trong đó $0\colon X \to X$. $Q(X)$ là gì?
3. Hợp thành các mái $(2, 3)$ và $(6, 5)$ của phần 1.
:::
