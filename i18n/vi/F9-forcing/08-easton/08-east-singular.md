---
title: "Các bản số kỳ dị"
source: content/F9-forcing/08-easton/08-east-singular.md
source_hash: "12ba1339"
translator: agent
reviewed_by: ""
---

Định lý Easton không nói gì về $2^\kappa$ với $\kappa$ kỳ dị. Trong tích không có tọa độ nào cho $\kappa$. Vậy còn lại bao nhiêu tự do?

## Lũy thừa của một bản số kỳ dị

Cho $\kappa$ là một bản số kỳ dị. Như trước đây, $2^{<\kappa}$ là cận trên nhỏ nhất của $2^\mu$ với $\mu < \kappa$. Trong ZFC, ta có
$$ 2^\kappa = (2^{<\kappa})^{\operatorname{cf}(\kappa)} . $$ {#eq:east-singular-power}
Để thấy đẳng thức này, đặt $\theta = \operatorname{cf}(\kappa)$, và viết $\kappa$ thành cận trên nhỏ nhất của các bản số $\kappa_\alpha < \kappa$ với $\alpha < \theta$. Mỗi tập $X \subseteq \kappa$ được xác định bởi dãy $(X \cap \kappa_\alpha)_{\alpha < \theta}$. Có nhiều nhất $(2^{<\kappa})^\theta$ dãy như vậy. Theo chiều ngược lại, ta có $(2^{<\kappa})^\theta \le (2^\kappa)^\theta = 2^\kappa$.

Vậy ta phải đếm các hàm từ $\operatorname{cf}(\kappa)$ vào $2^{<\kappa}$. Trong một mô hình của Easton, các hàm này đến từ một phần dưới nhỏ.

::: proposition prop:east-singular (Các bản số kỳ dị trong các mô hình của Easton)
Cho $M[G]$ như trong @thm:east-easton, cho $\kappa$ là một bản số kỳ dị, và đặt $\rho = 2^{<\kappa}$, tính trong $M[G]$. Khi đó trong $M[G]$ ta có
$$ 2^\kappa = \begin{cases} \rho & \text{nếu } \operatorname{cf}(\rho) > \kappa, \\ \rho^+ & \text{nếu } \operatorname{cf}(\rho) \le \kappa . \end{cases} $$
Trường hợp thứ nhất xảy ra khi và chỉ khi các giá trị $2^\mu$ với $\mu < \kappa$ không đổi từ một $\mu$ nào đó trở lên.
:::

::: proof
Đặt $\theta = \operatorname{cf}(\kappa)$. Đây là một bản số chính quy nhỏ hơn $\kappa$, và là cùng một bản số trong $M$ và trong $M[G]$. Trước hết ta đếm các hàm từ $\theta$ vào $\rho$ trong $M[G]$. Theo @cor:east-low, mọi hàm này đều thuộc $M[G^{\le \theta}]$. Chứng minh của @thm:east-easton cho thấy rằng trong $M$, bản số $|\mathbb{P}^{\le \theta}|$ không vượt quá bản số $\nu$, trong đó $\nu$ là $2^\theta$ trong $M[G]$. Vậy $|\mathbb{P}^{\le \theta}|$ không vượt quá $\rho$.

*Các tên.* Ta làm việc trong $M$. Mỗi hàm từ $\theta$ vào $\rho$ trong $M[G^{\le \theta}]$ có một tên thuộc dạng đơn giản. Với mỗi $\xi < \theta$, ta cần một phản xích có lực lượng không vượt quá $\theta$, và với mỗi phần tử của phản xích đó, ta cần một giá trị nhỏ hơn $\rho$. Dữ liệu này là một hàm từ $\theta \times \theta$ vào $\mathbb{P}^{\le \theta} \times \rho$ (ta có thể liệt kê mỗi phản xích với các phần tử lặp lại). Có nhiều nhất $\rho^\theta$ hàm như vậy. Do đó $\rho^\theta$ trong $M[G]$ không vượt quá bản số $\rho^\theta$ của $M$. Theo GCH trong $M$ và @prop:cof-gch-powers, bản số này là $\rho$ nếu $\theta < \operatorname{cf}(\rho)$, và là $\rho^+$ nếu $\operatorname{cf}(\rho) \le \theta$. Hãy chú ý rằng $\theta < \kappa \le \rho$.

*Hai trường hợp.* Ta làm việc trong $M[G]$. Theo @eq:east-singular-power, ta có $\rho \le 2^\kappa = \rho^\theta \le \rho^+$. Luật độ đồng cuối nói rằng $\operatorname{cf}(2^\kappa) > \kappa$. Nếu $\operatorname{cf}(\rho) \le \kappa$, thì $2^\kappa \ne \rho$, và vì vậy $2^\kappa = \rho^+$. Nếu $\operatorname{cf}(\rho) > \kappa$, thì $\theta < \operatorname{cf}(\rho)$, và phép đếm cho $2^\kappa \le \rho$.

*Khi nào $\operatorname{cf}(\rho) > \kappa$?* Nếu $2^\mu = \rho$ với mọi $\mu$ thỏa mãn $\mu_0 \le \mu < \kappa$, thì $\operatorname{cf}(\rho) > \mu$ với mọi $\mu$ như vậy. Vậy $\operatorname{cf}(\rho) \ge \kappa$. Bản số $\operatorname{cf}(\rho)$ là chính quy còn $\kappa$ thì không, nên $\operatorname{cf}(\rho) > \kappa$. Nếu không có chỗ nào mà từ đó trở lên các giá trị không đổi, thì $\rho$ là cận trên nhỏ nhất của các giá trị $2^{\kappa_\alpha}$ với $\alpha < \theta$, và $\rho$ không bằng giá trị nào trong số đó. Vậy $\operatorname{cf}(\rho) = \theta \le \kappa$.
:::

Vậy $2^\kappa$ lại là giá trị nhỏ nhất mà hai luật cho phép, khi đã cho các giá trị ở dưới $\kappa$.

::: example ex:east-aleph-omega (Hai giá trị tại ℵ_ω)
*Mô hình thứ nhất.* Cho $E(\aleph_n) = \aleph_{n + 2}$ với mọi $n \in \omega$. Khi đó $\rho = 2^{<\aleph_\omega} = \sup_n \aleph_{n + 2} = \aleph_\omega$. Độ đồng cuối của $\rho$ là $\aleph_0$. Vậy $2^{\aleph_\omega} = \aleph_{\omega + 1}$. GCH không đúng tại mỗi $\aleph_n$, và GCH đúng tại $\aleph_\omega$.

*Mô hình thứ hai.* Cho $E(\aleph_n) = \aleph_{\omega + 1}$ với mọi $n \in \omega$. Khi đó $\rho = \aleph_{\omega + 1}$. Độ đồng cuối của $\rho$ lớn hơn $\aleph_\omega$, nên $2^{\aleph_\omega} = \aleph_{\omega + 1}$. Với $E(\aleph_n) = \aleph_{\omega + 5}$ thay cho $\aleph_{\omega + 1}$, ta được $2^{\aleph_\omega} = \aleph_{\omega + 5}$ (@fig:east-singular, bên phải).
:::

::: figure fig:east-singular {fig=f9-east-singular width=0.92}
Giá trị tại $\aleph_\omega$. Bên trái: các giá trị $2^{\aleph_n} = \aleph_{n + 2}$ tăng đến $\aleph_\omega$, và độ đồng cuối của $\aleph_\omega$ quá nhỏ. Vậy $2^{\aleph_\omega}$ cao hơn một bước. Bên phải: các giá trị không đổi, $2^{\aleph_n} = \aleph_{\omega + 5}$, và $2^{\aleph_\omega}$ là cùng một bản số đó.
:::

## Giả thuyết về bản số kỳ dị

Với $\kappa$ kỳ dị, ta có $\kappa^{\operatorname{cf}(\kappa)} > \kappa$ theo @thm:cof-power-cof, và ta còn có $\kappa^{\operatorname{cf}(\kappa)} \ge 2^{\operatorname{cf}(\kappa)}$. Nếu chặn thứ hai nhỏ, thì $\kappa^+$ là giá trị nhỏ nhất có thể.

::: definition def:east-sch (Giả thuyết về bản số kỳ dị)
**Giả thuyết về bản số kỳ dị**, viết tắt là SCH, nói rằng: nếu $\kappa$ là một bản số kỳ dị thỏa mãn $2^{\operatorname{cf}(\kappa)} < \kappa$, thì $\kappa^{\operatorname{cf}(\kappa)} = \kappa^+$.
:::

Một số sách dùng một dạng khác: nếu $\kappa$ là một bản số giới hạn mạnh kỳ dị, thì $2^\kappa = \kappa^+$. Từ SCH suy ra dạng này. Nếu $\kappa$ là một bản số giới hạn mạnh, thì $2^{\operatorname{cf}(\kappa)} < \kappa$ và $2^{<\kappa} = \kappa$. Vậy @eq:east-singular-power cho $2^\kappa = \kappa^{\operatorname{cf}(\kappa)} = \kappa^+$. Dạng thứ hai chỉ nói về các bản số giới hạn mạnh, và chúng tôi không khẳng định rằng dạng này suy ra dạng thứ nhất.

::: proposition prop:east-sch-models (SCH trong các mô hình của Easton)
Từ GCH suy ra SCH. Nếu $M[G]$ như trong @thm:east-easton, thì SCH đúng trong $M[G]$.
:::

::: proof
Khẳng định thứ nhất là phần 2 của @prop:cof-gch-powers. Để chứng minh khẳng định thứ hai, cho $\kappa$ là kỳ dị trong $M[G]$ với $\theta = \operatorname{cf}(\kappa)$ và $2^\theta < \kappa$ trong $M[G]$. Như trong chứng minh trước, mọi hàm từ $\theta$ vào $\kappa$ trong $M[G]$ đều thuộc $M[G^{\le \theta}]$, và $|\mathbb{P}^{\le \theta}| \le 2^\theta < \kappa$. Vậy số các hàm này không vượt quá bản số $\kappa^\theta$ của $M$. Theo GCH trong $M$, bản số này là $\kappa^+$. Theo @thm:cof-power-cof, số các hàm không nhỏ hơn $\kappa^+$.
:::

Vậy ta không thể làm cho SCH sai bằng một tích Easton trên một mô hình của GCH. SCH có là một định lý của ZFC không?

## Định lý Silver

Năm 1974, Jack Silver trình bày một định lý của ZFC về các bản số kỳ dị.

::: theorem thm:east-silver (Silver)
Cho $\kappa$ là một bản số kỳ dị có độ đồng cuối không đếm được. Nếu $2^\mu = \mu^+$ với mỗi bản số vô hạn $\mu < \kappa$, thì $2^\kappa = \kappa^+$.
:::

Vậy một bản số kỳ dị có độ đồng cuối không đếm được không bao giờ là chỗ đầu tiên GCH không đúng. Chẳng hạn, nếu $2^{\aleph_\alpha} = \aleph_{\alpha + 1}$ với mọi $\alpha < \omega_1$, thì $2^{\aleph_{\omega_1}} = \aleph_{\omega_1 + 1}$.

Chứng minh đầu tiên của Silver dùng một siêu lũy thừa generic [@silver1975]. Chúng tôi trình bày chứng minh của Baumgartner và Prikry, chỉ dùng các tập dừng [@baumgartnerprikry1976]. Ý tưởng như sau. Mỗi tập con $X \subseteq \kappa$ được mô tả bởi các đoạn đầu $X \cap \kappa_\alpha$ của nó. Do GCH ở dưới $\kappa$, tại $\alpha$ chỉ có $\kappa_\alpha^+$ đoạn đầu có thể có. Vậy $X$ trở thành một hàm trên $\operatorname{cf}(\kappa)$ với các giá trị nhỏ. Hai tập khác nhau cho hai hàm khác nhau từ một chỗ nào đó trở lên. Có thể có bao nhiêu hàm với tính chất này? Hai bổ đề sau cho câu trả lời, và khi đọc lần đầu, bạn có thể bỏ qua các chứng minh của chúng.

Trong phần còn lại của mục này, ta cố định những đối tượng sau.

- Bản số $\kappa$ là một bản số kỳ dị với $\theta = \operatorname{cf}(\kappa) > \omega$, và $2^\mu < \kappa$ với mỗi $\mu < \kappa$.
- Dãy $(\kappa_\alpha)_{\alpha < \theta}$ là một dãy tăng các bản số vô hạn với cận trên nhỏ nhất $\kappa$. Dãy này *liên tục*: $\kappa_\alpha = \sup_{\beta < \alpha} \kappa_\beta$ với mỗi $\alpha < \theta$ giới hạn. Ta có được dãy này từ một dãy đồng cuối, nếu lấy cận trên nhỏ nhất tại các bước giới hạn. Các cận trên nhỏ nhất này nhỏ hơn $\kappa$ vì $\alpha < \theta = \operatorname{cf}(\kappa)$.

Hai hàm $f$ và $g$ với miền xác định $\theta$ là *hầu rời nhau* nếu tập $\{\alpha < \theta : f(\alpha) = g(\alpha)\}$ bị chặn trong $\theta$ (@fig:east-silver). Một họ là hầu rời nhau nếu hai phần tử khác nhau bất kỳ của họ là hầu rời nhau.

::: figure fig:east-silver {fig=f9-east-silver width=0.9}
Các hàm hầu rời nhau dưới một bản số kỳ dị. Trục hoành là $\theta = \operatorname{cf}(\kappa)$, và bậc thang màu xám có các độ cao $\kappa_\alpha$. Hai hàm $f$ (chấm tròn) và $g$ (vòng tròn) bằng nhau tại một số chỗ ở bên trái và không bằng nhau ở chỗ nào kể từ đường nét đứt. Trên một tập dừng, $f$ nằm dưới một độ cao cố định $\kappa_\beta$.
:::

::: lemma lem:east-small-values (Các giá trị trong những tập nhỏ)
Cho $F$ là một họ hầu rời nhau gồm các hàm $f$ có miền xác định $\theta$ và $f(\alpha) \in A_\alpha$ với mỗi $\alpha$. Nếu tập $S = \{\alpha < \theta : |A_\alpha| \le \kappa_\alpha\}$ là dừng trong $\theta$, thì $|F| \le \kappa$.
:::

::: proof
Với $\alpha \in S$, ta thay $A_\alpha$ bằng ảnh của nó qua một đơn ánh vào $\kappa_\alpha$. Các hàm $f \in F$ thay đổi theo, và chúng vẫn hầu rời nhau. Vậy ta có thể giả sử $A_\alpha \subseteq \kappa_\alpha$ với $\alpha \in S$. Các số thứ tự giới hạn nhỏ hơn $\theta$ tạo thành một tập club. Vậy tập $S'$ gồm mọi số thứ tự giới hạn thuộc $S$ cũng là dừng.

*Một hàm.* Cho $f \in F$ và $\alpha \in S'$. Khi đó $f(\alpha) < \kappa_\alpha = \sup_{\beta < \alpha} \kappa_\beta$. Vậy có một $r(\alpha) < \alpha$ nhỏ nhất thỏa mãn $f(\alpha) < \kappa_{r(\alpha)}$. Hàm $r$ là hàm lùi trên $S'$. Theo bổ đề Fodor (@thm:club-fodor), có một tập dừng $T_f \subseteq S'$ và một $\beta_f < \theta$ sao cho $r(\alpha) = \beta_f$ với mọi $\alpha \in T_f$. Vậy trên $T_f$, hàm $f$ bị chặn bởi một bản số cố định: $f(\alpha) < \kappa_{\beta_f}$ với mọi $\alpha \in T_f$.

*Mọi hàm.* Ta cho ứng $f$ với cặp $(T_f, f \restriction T_f)$. Ánh xạ này là đơn ánh. Nếu $f$ và $g$ có cùng một cặp, thì chúng bằng nhau trên tập dừng $T_f$, và tập này không bị chặn trong $\theta$. Vậy $f = g$, vì $F$ hầu rời nhau. Bây giờ ta đếm các cặp. Có nhiều nhất $2^\theta$ tập $T_f$. Với một tập $T$ và một $\beta < \theta$, có nhiều nhất $\kappa_\beta^\theta$ hàm từ $T$ vào $\kappa_\beta$. Cho $\mu$ là số lớn hơn trong hai số $\kappa_\beta$ và $\theta$. Khi đó $\kappa_\beta^\theta \le 2^\mu < \kappa$. Vậy số các cặp không vượt quá $2^\theta \cdot \theta \cdot \kappa = \kappa$.
:::

Nếu các hàm có thể nhận $\kappa_\alpha^+$ giá trị, ta không thể dùng trực tiếp bổ đề Fodor. Mẹo ở đây là so sánh các hàm với nhau. Dưới một hàm $f$, tại mỗi $\alpha$ chỉ có ít giá trị, vì một số thứ tự nhỏ hơn $\kappa_\alpha^+$ có nhiều nhất $\kappa_\alpha$ phần tử đứng trước.

::: lemma lem:east-next-values (Các giá trị trong những tập có lực lượng kế tiếp)
Cho $F$ là một họ hầu rời nhau gồm các hàm $f$ có miền xác định $\theta$ và $f(\alpha) \in A_\alpha$ với mỗi $\alpha$. Nếu tập $S = \{\alpha < \theta : |A_\alpha| \le \kappa_\alpha^+\}$ là dừng trong $\theta$, thì $|F| \le \kappa^+$.
:::

::: proof
Như trước, ta có thể giả sử $A_\alpha \subseteq \kappa_\alpha^+$ với $\alpha \in S$. Với $f \in F$ và một tập dừng $T \subseteq S$, đặt
$$ F_{f, T} = \{g \in F : g(\alpha) \le f(\alpha) \text{ với mọi } \alpha \in T\} , \qquad F_f = \bigcup_T F_{f, T} . $$

*Họ $F_f$ là nhỏ.* Với $\alpha \in T$, các giá trị $g(\alpha)$ với $g \in F_{f, T}$ thuộc tập $\{\gamma : \gamma \le f(\alpha)\}$. Lực lượng của tập này không vượt quá $\kappa_\alpha$, vì $f(\alpha) < \kappa_\alpha^+$. Vậy ta áp dụng được @lem:east-small-values cho họ $F_{f, T}$, và có $|F_{f, T}| \le \kappa$. Có nhiều nhất $2^\theta < \kappa$ tập $T$, và do đó $|F_f| \le \kappa$.

*Họ $F$ không quá lớn.* Giả sử $|F| > \kappa^+$. Cho $F' \subseteq F$ là một tập có lực lượng $\kappa^+$. Hợp $\bigcup_{f \in F'} F_f$ có lực lượng không vượt quá $\kappa^+ \cdot \kappa = \kappa^+$. Vậy có một $g \in F$ không thuộc $F_f$ nào với $f \in F'$.

Cho $f \in F'$. Khi đó $g \notin F_f$ nói rằng tập $\{\alpha \in S : g(\alpha) \le f(\alpha)\}$ không phải là tập dừng. Tập $S$ là dừng, và $S$ là hợp của tập này và tập $T = \{\alpha \in S : f(\alpha) < g(\alpha)\}$. Hợp của hai tập không dừng là một tập không dừng. Vậy $T$ là dừng, và $T$ cho thấy $f \in F_{g, T} \subseteq F_g$. Lập luận này đúng với mỗi $f \in F'$. Vậy $F' \subseteq F_g$, và $\kappa^+ \le \kappa$. Đây là một mâu thuẫn.
:::

::: proof
Ta chứng minh @thm:east-silver. Nếu $2^\mu = \mu^+$ với mọi $\mu < \kappa$ vô hạn, thì $2^\mu < \kappa$ với các $\mu$ này, vì $\kappa$ là một bản số giới hạn. Vậy ta ở trong tình huống trên. Với $X \subseteq \kappa$, cho $f_X$ là hàm trên $\theta$ thỏa mãn
$$ f_X(\alpha) = X \cap \kappa_\alpha \in \mathcal{P}(\kappa_\alpha) . $$
Cho $X \ne Y$. Có một $\xi < \kappa$ thuộc đúng một trong hai tập. Giả sử $\xi < \kappa_\beta$. Khi đó $f_X(\alpha) \ne f_Y(\alpha)$ với mọi $\alpha \ge \beta$. Vậy các hàm $f_X$ tạo thành một họ hầu rời nhau với $2^\kappa$ phần tử. Theo giả thiết, $|\mathcal{P}(\kappa_\alpha)| = \kappa_\alpha^+$ với mỗi $\alpha < \theta$. Theo @lem:east-next-values, ta có $2^\kappa \le \kappa^+$.
:::

Chứng minh đã dùng những gì? Chứng minh chỉ cần $2^{\kappa_\alpha} = \kappa_\alpha^+$ với một tập dừng các $\alpha < \theta$. Từ đó cũng suy ra $2^\mu < \kappa$ với mọi $\mu < \kappa$. Vậy định lý có một dạng mạnh hơn: nếu GCH đúng tại $\kappa_\alpha$ với một tập dừng các $\alpha$, thì GCH đúng tại $\kappa$. Trong @exr:east-silver-two, bạn sẽ đổi các giá trị ở dưới $\kappa$ thành $\kappa_\alpha^{++}$.

Bổ đề Fodor cần $\theta > \omega$. Vậy chứng minh này không nói gì về $\aleph_\omega$.

## Độ đồng cuối đếm được

GCH có thể sai tại $\aleph_\omega$ và đúng ở dưới $\aleph_\omega$ không? Ở đây ZFC không quyết định câu trả lời, nếu sự tồn tại của một số loại bản số lớn là phi mâu thuẫn. Chúng tôi phát biểu ba kết quả. Các chứng minh của chúng vượt xa phạm vi cuốn sách này.

- Menachem Magidor bắt đầu từ một mô hình có một bản số siêu compact. Ông xây dựng một mô hình mà trong đó $\aleph_\omega$ là một bản số giới hạn mạnh và $2^{\aleph_\omega} > \aleph_{\omega + 1}$ [@magidor1977]. Vậy SCH sai trong mô hình này.
- Trong một bài báo thứ hai, ông dùng những bản số còn lớn hơn. Trong mô hình mới, GCH đúng ở dưới $\aleph_\omega$, và $2^{\aleph_\omega} = \aleph_{\omega + 2}$ [@magidor1977a]. Vậy trong mô hình này, định lý Silver không đúng đối với $\aleph_\omega$.
- Saharon Shelah phát hiện rằng ZFC cho một chặn. Nếu $\aleph_\omega$ là một bản số giới hạn mạnh, thì $2^{\aleph_\omega} < \aleph_{\omega_4}$ [@shelah1994].

Mục 10.8 nêu tên các bản số lớn mà Magidor đã dùng để bắt đầu. Chỉ số $\omega_4$ trong định lý của Shelah không phải là lỗi in. Chỉ số này đến từ lý thuyết của ông về các độ đồng cuối có thể có của những tích như $\prod_n \aleph_n$, và @exr:east-increasing là bước đầu tiên vào lý thuyết đó.

::: check chk:east-singular
1. Cho $E(\aleph_0) = \aleph_{\omega + 3}$ là giá trị duy nhất. Tìm $2^{\aleph_\omega}$ trong $M[G]$.
2. Cho $E(\aleph_\alpha) = \aleph_{\alpha + 2}$ với mỗi $\aleph_\alpha$ chính quy mà $\alpha < \omega_1$. Tìm $2^{\aleph_{\omega_1}}$ trong $M[G]$.
3. Chứng minh của @lem:east-small-values dùng tính liên tục của dãy $(\kappa_\alpha)$ ở chỗ nào?
4. Cho $\kappa = \aleph_{\omega_1}$, và giả sử GCH đúng tại $\aleph_{\alpha + 1}$ với mọi $\alpha < \omega_1$, còn tại các chỗ khác ta không biết GCH có đúng hay không. Dạng mạnh hơn của định lý Silver có áp dụng được không?
:::
