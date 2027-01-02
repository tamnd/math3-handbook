---
title: "Các trường hữu hạn như một mô hình"
source: content/T6-class-field-theory/02-class-formations/01-clfm-opening.md
source_hash: "02f97027"
translator: agent
reviewed_by: ""
---

Cho $k$ là một trường hữu hạn có $q$ phần tử, và cho $k_n$ là mở rộng bậc $n$ của nó bên trong một bao đóng đại số $\bar k$. Nhóm $\operatorname{Gal}(k_n/k)$ là nhóm cyclic cấp $n$, và tự đẳng cấu Frobenius $x \mapsto x^q$ sinh ra nó. Các ánh xạ $\operatorname{Gal}(k_{mn}/k) \to \operatorname{Gal}(k_n/k)$ gửi Frobenius đến Frobenius. Vậy nhóm Galois tuyệt đối là giới hạn
$$ G_k = \operatorname{Gal}(\bar k/k) = \varprojlim_n \mathbb{Z}/n = \widehat{\mathbb{Z}} , $$
và Frobenius ứng với $1 \in \widehat{\mathbb{Z}}$. Chương này dùng nhóm này làm mô hình. Mọi dấu trong chương đều được kiểm tra trên nó.

## Các nhóm của mô hình

Cho $G$ tác động lên $\mathbb{Z}$ bằng tác động tầm thường. Hai nhóm đối đồng điều đầu tiên dễ tìm. Một đồng cấu chéo vào một môđun có tác động tầm thường là một đồng cấu, nên $H^1(G, \mathbb{Z}) = \operatorname{Hom}_c(G, \mathbb{Z})$. Nhóm này bằng $0$ với một nhóm profinite $G$, vì một đồng cấu liên tục có ảnh hữu hạn, và $\mathbb{Z}$ không có nhóm con hữu hạn nào khác $0$. Với $H^2$, dãy $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ cho đẳng cấu @eq:grco-characters:
$$ \delta \colon \operatorname{Hom}_c(G, \mathbb{Q}/\mathbb{Z}) = H^1(G, \mathbb{Q}/\mathbb{Z}) \to H^2(G, \mathbb{Z}) . $$ {#eq:clfm-delta-characters}
Với $G = \widehat{\mathbb{Z}}$, một đặc trưng liên tục $\chi$ được cho bởi giá trị $\chi(1)$ của nó, và mỗi giá trị trong $\mathbb{Q}/\mathbb{Z}$ đều xuất hiện. Vậy $H^2(\widehat{\mathbb{Z}}, \mathbb{Z}) \cong \mathbb{Q}/\mathbb{Z}$, với $\delta\chi \mapsto \chi(1)$.

Điều tương tự đúng với mỗi tầng hữu hạn. Cho $G = \operatorname{Gal}(k_n/k)$ với phần tử sinh $F$ là phần tử Frobenius. Một đặc trưng của $G$ được cho bởi $\chi(F)$, một phần tử của $\frac1n\mathbb{Z}/\mathbb{Z}$. Vậy
$$ H^1(G, \mathbb{Z}) = 0 , \qquad H^2(G, \mathbb{Z}) \cong \tfrac1n\mathbb{Z}/\mathbb{Z} , \quad \delta\chi \mapsto \chi(F) . $$ {#eq:clfm-model-groups}
Nhóm $H^2(G, \mathbb{Z})$ là nhóm cyclic cấp $n = |G|$. Lớp $\delta\chi_0$ với $\chi_0(F) = \frac1n$ sinh ra nó. Mỗi nhóm con $H$ của $G$ lại là nhóm Galois của một tầng, cụ thể là của $k_n$ trên $k_m$ với một $m \mid n$ nào đó, và phần tử sinh của nó là phần tử Frobenius $F^m$ của $k_m$. Vậy hai sự kiện đó đúng với mọi nhóm con: $H^1(H, \mathbb{Z}) = 0$, và $H^2(H, \mathbb{Z})$ là nhóm cyclic cấp $|H|$.

::: example ex:clfm-model-four (Tầng bậc $4$)
Cho $n = 4$, nên $G = \{1, F, F^2, F^3\}$. Các đặc trưng là các $\chi_b$ với $\chi_b(F) = \frac b4$, trong đó $b = 0, 1, 2, 3$. Vậy $H^2(G, \mathbb{Z})$ có bốn phần tử $\delta\chi_b$. Nhóm con $H = \{1, F^2\}$ là nhóm Galois của $k_4$ trên $k_2$, với phần tử sinh $F^2$. Hạn chế của $\chi_1$ lên $H$ nhận giá trị $\chi_1(F^2) = \frac12$ tại phần tử sinh. Vậy hạn chế của $\delta\chi_1$ sinh ra $H^2(H, \mathbb{Z})$, một nhóm có cấp $2 = |H|$.
:::

## Hai nhóm cấp n

Nhóm bất biến $\mathbb{Z}^G = \mathbb{Z}$ có chuẩn $N_G = \sum_{\sigma \in G} \sigma$, và chuẩn này tác động lên môđun tầm thường như phép nhân với $n$. Vậy
$$ \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}^G/N_G\mathbb{Z} = \mathbb{Z}/n\mathbb{Z} , $$
tức là nhóm của @def:tcoh-tate-low. Nó là nhóm cyclic cấp $n$, như chính $G$. Có một đẳng cấu $G \to \mathbb{Z}/n\mathbb{Z}$ gửi $F$ đến $1$. Nó phụ thuộc vào cách chọn $F$. Nhưng $F$ không phải là một phần tử sinh tùy ý: nó là Frobenius, và trường chọn nó.

Ta có thể viết đẳng cấu này bằng phần tử sinh $u = \delta\chi_0$ của $H^2(G, \mathbb{Z})$. Frobenius $F$ là phần tử duy nhất sao cho $\chi_0(F) = \frac1n$. Vậy $F \mapsto 1$ là ánh xạ $g \mapsto n\chi_0(g)$. Trong ngôn ngữ của chương này, ánh xạ đó trở thành một tích cup: Mục 2.2 chỉ ra rằng $g \mapsto \bar g \cup u$ gửi $F$ đến $1$ (@prop:clfm-character-cup).

## Câu hỏi

Chương 3 tính cùng các nhóm này cho một mở rộng $L/K$ của các trường địa phương với nhóm $G$, với nhóm nhân $L^\times$ thay cho $\mathbb{Z}$. Định lý 90 của Hilbert cho $H^1(H, L^\times) = 0$ với mỗi nhóm con $H$ (@thm:grco-hilbert-90). Hóa ra nhóm $H^2(G, L^\times)$ là nhóm cyclic cấp $|G|$, với một phần tử sinh mà trường chọn. Các trường hữu hạn gợi ra một câu hỏi.

> Cho $G$ là một nhóm hữu hạn và $C$ là một $G$-môđun. Giả sử $H^2(G, C)$ là nhóm cyclic cấp $|G|$ với một phần tử sinh $u$. Tích cup với $u$ có cho một đẳng cấu giữa $G^{\mathrm{ab}}$ và $C^G/N_GC$ không?

Với một trường địa phương, câu trả lời sẽ cho một đẳng cấu giữa $\operatorname{Gal}(L/K)^{\mathrm{ab}}$ và $K^\times/N_{L/K}L^\times$. Đó là lý thuyết trường lớp địa phương.

Để có thể đặt câu hỏi này một cách đúng đắn, trước hết ta cần một tích cup ở các bậc âm. Theo @prop:tcoh-agree và @prop:grco-h1-homology, nhóm $G^{\mathrm{ab}}$ là $H_1(G, \mathbb{Z}) = \widehat{H}^{-2}(G, \mathbb{Z})$, và $C^G/N_GC$ là $\widehat{H}^0(G, C)$. Vậy ta cần một tích
$$ \widehat{H}^{-2}(G, \mathbb{Z}) \times \widehat{H}^{2}(G, C) \to \widehat{H}^{0}(G, C) . $$
Tích cup của A10 (@def:grco-cup) chỉ có ở các bậc từ $0$ trở lên. Mục 2.2 mở rộng nó đến mọi bậc. Mục 2.3 trả lời câu hỏi bằng định lý của Tate. Câu trả lời là có nếu điều kiện cũng đúng với mọi nhóm con, cùng với $H^1 = 0$. Các Mục 2.4 đến 2.7 biến câu trả lời thành một lý thuyết về các thành hệ lớp, trong đó các trường hữu hạn là ví dụ đầu tiên.

::: check chk:clfm-opening
1. Với $G = \operatorname{Gal}(k_6/k)$, những đặc trưng $\chi$ nào làm cho $\delta\chi$ là một phần tử sinh của $H^2(G, \mathbb{Z})$?
2. Cho $H = \{1, F^3\}$ trong $G = \operatorname{Gal}(k_6/k)$. Mở rộng con nào của $k_6/k$ thuộc về $H$, và hạn chế của $\delta\chi_0$ lên $H$ là gì?
3. Cho $G$ là một nhóm hữu hạn cấp $n$ tác động lên $\mathbb{Q}/\mathbb{Z}$ bằng tác động tầm thường. Chỉ ra rằng $\widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z}) = \frac1n\mathbb{Z}/\mathbb{Z}$.
:::
