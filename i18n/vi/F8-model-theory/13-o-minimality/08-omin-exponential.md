---
title: "Thêm nhiều hàm nữa"
source: content/F8-model-theory/13-o-minimality/08-omin-exponential.md
source_hash: "5bc3c11b"
translator: agent
reviewed_by: ""
---

Trong mọi ví dụ cho tới đây, phép khử lượng từ mô tả các tập định nghĩa được, và ta đọc ra được tính o-cực tiểu từ đó. Mục này phát biểu bốn định lý về các số thực. Chứng minh của chúng dùng những phần của giải tích và hình học mà cuốn sách này không trình bày. Không chứng minh nào trong tập này dựa vào bốn định lý ấy.

## Các hàm giải tích trên một hộp

Một *hàm giải tích hạn chế* là một hàm $f \colon \mathbb{R}^p \to \mathbb{R}$ bằng $0$ ở ngoài hộp $[-1, 1]^p$ và trùng trên hộp ấy với một hàm giải tích thực trên một tập mở chứa hộp. Gọi $\mathbb{R}_{\mathrm{an}}$ là trường sắp thứ tự $\mathbb{R}$ cùng với tất cả các hàm này, với mọi $p \geq 1$.

::: theorem thm:omin-gabrielov (Các hàm giải tích hạn chế, phát biểu)
Cấu trúc $\mathbb{R}_{\mathrm{an}}$ là o-cực tiểu.
:::

Về chứng minh, xem [@gabrielov1968] và [@vandendries1986]. Phụ lục của [@bhardwajvandendries2022] mô tả các tập định nghĩa được, không kèm chứng minh.

Hàm $\sin(\pi x)$ trên $[-1, 1]$ là một hàm giải tích hạn chế. Bằng cách đổi tỉ lệ, ta thấy hàm sin định nghĩa được trong $\mathbb{R}_{\mathrm{an}}$ trên mỗi khoảng bị chặn. Trên toàn bộ $\mathbb{R}$ thì hàm sin không định nghĩa được, vì các không điểm của nó. Hộp phải là hộp đóng: hàm $\sin(1/x)$ giải tích trên $(0, 1]$, nhưng không giải tích trên bất kỳ tập mở nào chứa $[0, 1]$, và @ex:omin-oscillation cho thấy rằng không cấu trúc o-cực tiểu nào chứa hàm này.

## Hàm mũ

Gọi $\mathbb{R}_{\mathrm{exp}}$ là trường sắp thứ tự $\mathbb{R}$ cùng với hàm $x \mapsto e^x$.

::: theorem thm:omin-wilkie (Hàm mũ, phát biểu)
Cấu trúc $\mathbb{R}_{\mathrm{exp}}$ là o-cực tiểu. Trường sắp thứ tự $\mathbb{R}$ cùng với cả hàm mũ lẫn mọi hàm giải tích hạn chế cũng là o-cực tiểu.
:::

Phát biểu thứ nhất là của Wilkie [@wilkie1996]. Định lý của ông còn mô tả các tập định nghĩa được: mỗi tập như vậy là một hình chiếu của tập không điểm của một đa thức theo $x_1, \dots, x_n, e^{x_1}, \dots, e^{x_n}$ [@bhardwajvandendries2022, Phụ lục]. Về phát biểu thứ hai, xem [@vandendriesmacintyremarker1994].

Cùng với @cor:omin-elementary và các kết quả của các Mục 13.4 đến 13.7, định lý này có nhiều hệ quả. Sau đây là một hệ quả. Với $k$ cố định, xét tất cả các hàm
$$ x \mapsto c_1 x^{a_1} + \dots + c_k x^{a_k} \qquad (x > 0) $$
với các hệ số thực $c_i$ và các số mũ thực $a_i$. Vì $x^a = e^{a \log x}$, các hàm này tạo thành một họ định nghĩa được trong $\mathbb{R}_{\mathrm{exp}}$. Theo @cor:omin-uniform, có một số $N(k)$ sao cho mỗi hàm của họ có nhiều nhất $N(k)$ không điểm hoặc bằng $0$ trên một khoảng. Cận này không phụ thuộc vào các số mũ.

Với trường số thực cùng với thứ tự của nó, mỗi hàm định nghĩa được tăng không nhanh hơn một lũy thừa nào đó (@prop:rcfm-growth). Trong $\mathbb{R}_{\mathrm{exp}}$, điều này sai. Giữa hai trường hợp này không có trường hợp nào khác.

::: theorem thm:omin-miller (Độ tăng, phát biểu)
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ o-cực tiểu của trường sắp thứ tự $\mathbb{R}$ các số thực. Khi đó một trong hai điều sau đúng.

1. Với mỗi hàm định nghĩa được $f \colon \mathbb{R} \to \mathbb{R}$, có $N$ sao cho $\lvert f(x) \rvert \leq x^N$ với mọi $x$ đủ lớn.
2. Hàm mũ định nghĩa được trong $\mathfrak{M}$.
:::

Đây là định lý của Miller [@miller1994]. Giả thiết nói về trường $\mathbb{R}$, không phải về một trường đóng thực tùy ý. @exr:omin-real-power xét hàm $x^{\sqrt{2}}$ theo quan điểm này.

## Các điểm hữu tỉ

Định lý cuối cùng nối các tập định nghĩa được với lý thuyết số. *Độ cao* của một số hữu tỉ $\frac{a}{b}$ viết dưới dạng tối giản là $\max(\lvert a \rvert, \lvert b \rvert)$, và độ cao của một điểm của $\mathbb{Q}^n$ là số lớn nhất trong các độ cao của các tọa độ của nó. Với $X \subseteq \mathbb{R}^n$ và $T \geq 1$, gọi $N(X, T)$ là số các điểm của $X \cap \mathbb{Q}^n$ có độ cao không quá $T$. Một đường cong như $y = x^2$ có nhiều điểm hữu tỉ: số điểm có độ cao không quá $T$ xấp xỉ $T$ nhân với một hằng số. Định lý nói rằng ngoài các phần đại số như vậy, một tập định nghĩa được chỉ có ít điểm hữu tỉ. Gọi *phần đại số* $X^{\mathrm{alg}}$ của $X$ là hợp của tất cả các tập con nửa đại số, liên thông và vô hạn của $X$.

::: theorem thm:omin-pila-wilkie (Các điểm hữu tỉ, phát biểu)
Cho $X \subseteq \mathbb{R}^n$ với $n \geq 1$ là một tập định nghĩa được trong một mở rộng ngôn ngữ o-cực tiểu của trường sắp thứ tự $\mathbb{R}$. Với mỗi $\varepsilon > 0$, có một hằng số $c$ sao cho $N(X \setminus X^{\mathrm{alg}}, T) \leq c \, T^{\varepsilon}$ với mọi $T \geq 1$.
:::

Đây là định lý của Pila và Wilkie [@pilawilkie2006]. Một chứng minh, cùng với một phụ lục về các cấu trúc o-cực tiểu, có trong [@bhardwajvandendries2022].

::: example ex:omin-power-surface (Một phần đại số)
Đặt $X = \{(a, b, c) \in \mathbb{R}^3 : a, b \in (1, 2), \; c = a^b\}$, một tập định nghĩa được trong $\mathbb{R}_{\mathrm{exp}}$. Với mỗi số hữu tỉ $q \in (1, 2)$, đường cong gồm các điểm $(a, q, a^q)$ là nửa đại số và là tập con của $X^{\mathrm{alg}}$. Theo [@bhardwajvandendries2022, Phần mở đầu], các đường cong này tạo thành toàn bộ $X^{\mathrm{alg}}$. Vậy ở đây $X \setminus X^{\mathrm{alg}}$ không có điểm hữu tỉ nào, vì $b$ là số vô tỉ trên tập ấy.
:::

## Các họ tập con của đường thẳng

Tính o-cực tiểu cũng hạn chế cách một họ định nghĩa được có thể cắt các tập hữu hạn. Một họ $\mathcal{S}$ các tập con của $M$ *phá vỡ hoàn toàn* một tập hữu hạn $F \subseteq M$ nếu mỗi tập con của $F$ có dạng $F \cap S$ với $S \in \mathcal{S}$. *Số chiều VC* của $\mathcal{S}$ là cỡ lớn nhất của một tập hữu hạn mà $\mathcal{S}$ phá vỡ hoàn toàn, hoặc là $\infty$ nếu không có cỡ lớn nhất. Chương 12 trình bày thêm về con số này.

::: proposition prop:omin-vc-dimension (Số chiều VC hữu hạn)
Cho $\mathfrak{M}$ là o-cực tiểu, cho $Z \subseteq M^{m+1}$ là một tập định nghĩa được, và cho $k$ là một số sao cho mỗi $Z_x$ là hợp của nhiều nhất $k$ điểm và khoảng (@cor:omin-uniform). Khi đó họ các tập $Z_x$ với $x \in M^m$ có số chiều VC không quá $2k$. Họ tất cả các hợp của nhiều nhất $k$ khoảng có số chiều VC đúng bằng $2k$.
:::

::: proof
Cho $p_1 < \dots < p_{2k+1}$ là các điểm của $M$. Giả sử $S$ chứa $p_i$ với mọi $i$ lẻ và không chứa $p_i$ nào với $i$ chẵn. Nếu một điểm hoặc một khoảng là tập con của $S$, thì nó chứa nhiều nhất một $p_i$ với $i$ lẻ, vì giữa hai điểm như vậy có một điểm $p_i$ với $i$ chẵn. Có $k + 1$ chỉ số lẻ. Vậy $S$ không phải là hợp của $k$ điểm và khoảng, và không tập nào gồm $2k + 1$ điểm bị phá vỡ hoàn toàn.

Cho $F$ là một tập có $2k$ phần tử, và cho $F' \subseteq F$. Cắt $F'$ thành các khối tối đại gồm các phần tử kề nhau trong $F$. Giữa hai khối có một phần tử của $F \setminus F'$, nên có nhiều nhất $k$ khối. Với mỗi khối, có một khoảng chứa khối ấy và không chứa phần tử nào khác của $F$. Hợp của các khoảng này cắt ra $F'$ từ $F$.
:::

Chẳng hạn, họ các tập $\{x \in \mathbb{R} : p(x) > 0\}$ với mọi đa thức $p$ có bậc không quá $d$ có số chiều VC hữu hạn. Trái lại, các tập $\{x \in \mathbb{R} : \sin(ax) > 0\}$ với $a \in \mathbb{R}$ phá vỡ hoàn toàn các tập hữu hạn có mọi cỡ (@exr:omin-patterns).

::: check chk:omin-exponential

1. Hàm $x \mapsto \sin x$ trên $[0, 100]$ có định nghĩa được trong $\mathbb{R}_{\mathrm{an}}$ không? Hàm này có định nghĩa được trong trường sắp thứ tự $\mathbb{R}$ không?
2. Cho $X$ là đồ thị của hàm $x \mapsto 2^x$ trên $\mathbb{R}$. Tìm các điểm hữu tỉ của $X$ có tọa độ thứ nhất là số nguyên, và ước lượng có bao nhiêu điểm trong số đó có độ cao không quá $T$.
3. Họ tất cả các khoảng $(a, b)$ trong $\mathbb{R}$ có số chiều VC bằng bao nhiêu?
:::
