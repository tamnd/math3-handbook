---
title: "Ánh xạ thuận nghịch"
source: content/T6-class-field-theory/02-class-formations/05-clfm-reciprocity.md
source_hash: "868d23b6"
translator: agent
reviewed_by: ""
---

Trong một thành hệ lớp, mỗi tầng chuẩn tắc thỏa mãn các giả thiết của định lý của Tate, và lớp cơ bản là một phần tử sinh cố định. Vậy @cor:clfm-tate-ab cho một đẳng cấu không chứa sự lựa chọn nào. Nghịch đảo của nó là ánh xạ thuận nghịch. Mục này định nghĩa ánh xạ đó, tính nó bằng các đặc trưng, và tìm nó cho các trường hữu hạn.

## Định nghĩa

Cho $(G, C)$ là một thành hệ lớp, và cho $L/K$ là một tầng chuẩn tắc. Nhắc lại từ @eq:clfm-gbar đẳng cấu $\operatorname{Gal}(L/K)^{\mathrm{ab}} \to \widehat{H}^{-2}(\operatorname{Gal}(L/K), \mathbb{Z})$, $g \mapsto \bar g$.

::: definition def:clfm-reciprocity (Ánh xạ thuận nghịch) {lean="none: Mathlib không có thành hệ lớp"}
**Ánh xạ thuận nghịch** (reciprocity map) của tầng chuẩn tắc $L/K$ là đồng cấu
$$ \operatorname{rec}_{L/K} \colon C_K/N_{L/K}C_L \to \operatorname{Gal}(L/K)^{\mathrm{ab}} $$
nghịch đảo với $g \mapsto \bar g \cup u_{L/K}$. Với $a \in C_K$, ta viết $\operatorname{rec}_{L/K}(a)$ cho ảnh của lớp của $a$.
:::

Định nghĩa cần ánh xạ $g \mapsto \bar g \cup u_{L/K}$ là song ánh. Định lý tiếp theo nói rằng điều đó đúng.

::: theorem thm:clfm-reciprocity (Luật thuận nghịch) {lean="none: Mathlib không có thành hệ lớp"}
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp. Ánh xạ
$$ \operatorname{Gal}(L/K)^{\mathrm{ab}} \to C_K/N_{L/K}C_L , \qquad g \mapsto \bar g \cup u_{L/K} $$
là một đẳng cấu nhóm. Vậy $\operatorname{rec}_{L/K}$ là một đẳng cấu, và $a \mapsto \operatorname{rec}_{L/K}(a)$ là một đồng cấu từ $C_K$ lên $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ với hạt nhân $N_{L/K}C_L$.
:::

::: proof
Theo @rem:clfm-layer-tate, môđun $C_L$ trên $\operatorname{Gal}(L/K)$, với $u = u_{L/K}$, thỏa mãn các giả thiết của @thm:clfm-tate. Vậy @cor:clfm-tate-ab cho thấy $g \mapsto \bar g \cup u_{L/K}$ là một đẳng cấu lên $\widehat{H}^0(L/K) = C_K/N_{L/K}C_L$. Câu cuối cùng suy ra từ đó, vì $C_K \to C_K/N_{L/K}C_L$ là toàn ánh với hạt nhân $N_{L/K}C_L$.
:::

Đặc biệt, chỉ số $[C_K : N_{L/K}C_L]$ là $\lvert \operatorname{Gal}(L/K)^{\mathrm{ab}} \rvert$, và nó bằng $[L : K]$ khi $L/K$ là abel.

## Công thức đặc trưng

Định nghĩa của $\operatorname{rec}_{L/K}$ lấy nghịch đảo của một ánh xạ, nên nó không tính $\operatorname{rec}_{L/K}(a)$ cho một $a$ đã cho. Các đặc trưng của $\operatorname{Gal}(L/K)$ làm việc này. Một đồng cấu $\chi\colon \operatorname{Gal}(L/K) \to \mathbb{Q}/\mathbb{Z}$ có lớp $\delta\chi \in H^2(\operatorname{Gal}(L/K), \mathbb{Z})$ của @eq:clfm-delta-characters. Với $a \in C_K$, tích cup $a \cup \delta\chi$ nằm trong $H^2(\operatorname{Gal}(L/K), C_L \otimes \mathbb{Z}) = H^2(L/K)$.

::: proposition prop:clfm-character-formula (Công thức đặc trưng) {lean="none: Mathlib không có thành hệ lớp"}
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp. Với mọi $a \in C_K$ và mọi đồng cấu $\chi\colon \operatorname{Gal}(L/K) \to \mathbb{Q}/\mathbb{Z}$,
$$ \chi\big(\operatorname{rec}_{L/K}(a)\big) = \operatorname{inv}_{L/K}(a \cup \delta\chi) . $$ {#eq:clfm-character-formula}
:::

::: proof
Viết $\Gamma = \operatorname{Gal}(L/K)$, $n = \lvert \Gamma \rvert$, $u = u_{L/K}$ và $g = \operatorname{rec}_{L/K}(a)$. Khi đó lớp của $a$ trong $\widehat{H}^0(L/K)$ là $\bar g \cup u$. Đặc trưng $\chi$ phân tích qua $\Gamma^{\mathrm{ab}}$, nên $\chi(g)$ không phụ thuộc vào phần tử nâng của $g$ lên $\Gamma$. Ta tính trong bốn bước.

1. Theo tính kết hợp (phần 1 của @prop:clfm-cup-rules), $a \cup \delta\chi = (\bar g \cup u) \cup \delta\chi = \bar g \cup (u \cup \delta\chi)$.
2. Theo phần 2 của @prop:clfm-cup-rules ở các bậc $(2, 2)$, $u \cup \delta\chi = (-1)^{4}\,\delta\chi \cup u = \delta\chi \cup u$, trong đó ta đồng nhất $C_L \otimes \mathbb{Z}$ và $\mathbb{Z} \otimes C_L$ với $C_L$.
3. Lại theo tính kết hợp và @prop:clfm-character-cup, $\bar g \cup (\delta\chi \cup u) = (\bar g \cup \delta\chi) \cup u = (k + n\mathbb{Z}) \cup u$ với $k = n\tilde\chi(g)$.
4. Theo phần 1 của @lem:clfm-low-degrees, tích cup với lớp của $k \in \mathbb{Z} = \mathbb{Z}^\Gamma$ là phép nhân với $k$. Vậy $a \cup \delta\chi = ku$.

Bây giờ $\operatorname{inv}_{L/K}(ku) = k/n + \mathbb{Z} = \tilde\chi(g) + \mathbb{Z} = \chi(g)$.
:::

Các đặc trưng của một nhóm abel hữu hạn tách các phần tử của nó. Vậy @eq:clfm-character-formula xác định $\operatorname{rec}_{L/K}(a)$ trong $\operatorname{Gal}(L/K)^{\mathrm{ab}}$. Milne phát biểu cùng công thức này cho các trường địa phương và dẫn chiếu Serre cho chứng minh [@milne2020, Chapter III, Proposition 3.6]. Ở đây chứng minh dựa vào @prop:clfm-character-cup, mệnh đề mà chương trình của Mục 2.2 kiểm thử.

::: example ex:clfm-zhat-rec (Ánh xạ thuận nghịch của các trường hữu hạn)
Lấy thành hệ lớp $(\widehat{\mathbb{Z}}, \mathbb{Z})$ của @ex:clfm-zhat và tầng $K_n/K_m$. Ở đây $C_{K_m} = \mathbb{Z}$, và $N_{K_n/K_m}C_{K_n} = d\mathbb{Z}$ với $d = n/m$. Nhóm $\operatorname{Gal}(K_n/K_m)$ là nhóm cyclic cấp $d$ với phần tử sinh $F_{K_m}$.

Cho $a = 1 \in C_{K_m}$. Theo phần 1 của @prop:clfm-cup-rules, $1 \cup \delta\chi = \delta\chi$, và theo @eq:clfm-zhat-inv, bất biến của nó là $\chi(F_{K_m})$. Vậy @eq:clfm-character-formula trở thành
$$ \chi\big(\operatorname{rec}_{K_n/K_m}(1)\big) = \chi(F_{K_m}) \quad \text{với mọi đặc trưng } \chi . $$
Do đó $\operatorname{rec}_{K_n/K_m}(1) = F_{K_m}$, và $\operatorname{rec}_{K_n/K_m}(a) = aF_{K_m}$ với $a \in \mathbb{Z}$, theo ký hiệu cộng của $m\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}}$. Ánh xạ $\mathbb{Z}/d\mathbb{Z} \to \operatorname{Gal}(K_n/K_m)$ là đẳng cấu của Mục 2.1 gửi $1$ đến Frobenius.

Phép kiểm thử `TestCharacterCup` của gói `examples/T6/cup` kiểm tra @prop:clfm-character-cup với mọi nhóm cyclic cấp không quá $12$ và mọi đặc trưng của chúng. Với tầng bậc $d$ và $\chi_0(F) = \frac1d$, nó cho $\bar F \cup \delta\chi_0 = 1 + d\mathbb{Z}$, và đây là trường hợp $a = 1$ ở trên.
:::

Đây là phép kiểm tra dấu mà chương đã hứa. Chương 4 tìm thấy cùng quy tắc này cho các trường địa phương: ánh xạ thuận nghịch gửi một phần tử đơn trị hóa đến Frobenius trên mỗi mở rộng không phân nhánh. Milne chứng minh dạng này từ công thức đặc trưng [@milne2020, Chapter III, Lemma 3.7].

::: pitfall pit:clfm-rec-sign
Dấu của @prop:clfm-character-cup quyết định chiều của mọi ánh xạ thuận nghịch. Giả sử một phép tính cho $\bar g \cup \delta\chi = -n\tilde\chi(g)$. Khi đó @ex:clfm-zhat-rec sẽ cho $\operatorname{rec}(1) = -F_{K_m}$, nghịch đảo của Frobenius. Vậy một dấu bị mất trong một tích cup ở bậc âm không cho một định lý sai. Nó cho ánh xạ nghịch đảo, và lỗi chỉ lộ ra trong một phép kiểm tra như $(\widehat{\mathbb{Z}}, \mathbb{Z})$.
:::

::: check chk:clfm-reciprocity
1. Trong $(\widehat{\mathbb{Z}}, \mathbb{Z})$, tìm $\operatorname{rec}_{K_6/K_1}(4)$ và $\operatorname{rec}_{K_6/K_2}(4)$.
2. Cho $L/K$ là một tầng chuẩn tắc và $a \in N_{L/K}C_L$. Chỉ ra trực tiếp rằng $a \cup \delta\chi = 0$ với mọi đặc trưng $\chi$.
3. Vì sao đặc trưng $\chi$ trong @prop:clfm-character-formula chỉ đủ để tìm $\operatorname{rec}_{L/K}(a)$ trong $\operatorname{Gal}(L/K)^{\mathrm{ab}}$, chứ không phải trong $\operatorname{Gal}(L/K)$?
:::
