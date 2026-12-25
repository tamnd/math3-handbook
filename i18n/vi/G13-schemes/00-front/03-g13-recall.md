---
title: "Những gì G13 nhắc lại từ A7, F6 và G7"
source: content/G13-schemes/00-front/03-g13-recall.md
source_hash: "fac7ca80"
translator: agent
reviewed_by: ""
---

Cuốn sách này không chứng minh lại những gì A7, F6, G7 và phần còn lại của bao đóng của nó đã chứng minh. Trang này liệt kê những gì bốn chương đầu của nó nhắc lại, mỗi nhóm ý tưởng một đoạn ngắn, theo thứ tự các chương dùng chúng lần đầu. Mỗi đoạn nêu các nhãn của những tập trước, nên bạn có thể mở chính định nghĩa hay định lý đó. Từ Chương 5 trở đi, mỗi chương nhắc lại những gì nó cần ở chỗ nó cần đến. Các lược đồ trở lại trong nhiều chương nằm ở @sec:g13-how-to-use.

## Dùng từ Chương 1 trở đi

**Bó.** Một tiền bó trên một không gian $X$ cho một tập $F(U)$ với mỗi tập mở $U$, và một ánh xạ thu hẹp với mỗi bao hàm (@def:shv-presheaf). Nó là một bó khi mỗi họ lát cắt tương thích dán lại thành đúng một lát cắt (@def:shv-sheaf). Điều kiện này nói rằng một biểu đồ nhất định là một bộ cân bằng (@thm:shv-equalizer). Chương 1 lấy các bó vành và bó môđun, và kiểm tra điều kiện này trên một cơ sở của các tập mở.

**Thớ của một bó.** Thớ $F_x$ là đối giới hạn lọc của các tập $F(U)$ trên các tập mở $U$ chứa $x$, và ảnh của một lát cắt trong đó là mầm của nó (@def:shv-stalk). Mỗi phần tử của một đối giới hạn lọc đến từ một tầng, và hai phần tử bằng nhau khi chúng trở nên bằng nhau ở một tầng sau (@prop:lim-filtered-set). Hai lát cắt của một bó có cùng các mầm thì bằng nhau (@prop:shv-germs-equal). Một cấu xạ các bó là một đẳng cấu đúng khi nó là một song ánh trên mọi thớ (@thm:shv-stalks-iso).

**Bó hóa của một tiền bó.** Mỗi tiền bó $F$ có một bó hóa $F^{\#}$ với cùng các thớ, và mỗi cấu xạ từ $F$ đến một bó phân tích qua nó theo đúng một cách (@def:shv-sheafification, @thm:shv-sheafification). Bó hằng đến từ một tiền bó hằng theo cách này (@def:shv-constant, @prop:shv-constant). Bó chọc trời tại một điểm $x$ có cùng một giá trị trên mọi tập mở chứa $x$ (@def:shv-skyscraper).

**Các dãy khớp của bó.** Các bó nhóm abel trên một không gian tạo thành một phạm trù abel, và một dãy các bó như vậy là khớp đúng khi nó khớp trên mỗi thớ (@thm:shv-abelian). Một ánh xạ lên một bó không nhất thiết là toàn ánh trên các lát cắt toàn cục (@prop:shv-exponential). Chương 1 và Chương 8 dùng cả hai sự kiện này.

**Ảnh trực tiếp và ảnh ngược.** Với một ánh xạ liên tục $f : X \to Y$, bó $f_\ast F$ có các lát cắt $F(f^{-1}(V))$ trên $V$, và $f^{-1}G$ được dựng từ các lát cắt của $G$ ở gần ảnh (@def:shv-images). Hàm tử $f^{-1}$ là liên hợp trái của $f_\ast$ (@thm:shv-image-adjunction). Chương 1 dùng điều này để viết một ánh xạ các bó vành theo hai cách.

## Dùng từ Chương 2 trở đi

**Phổ của một vành.** $\operatorname{Spec} A$ là tập các iđêan nguyên tố của $A$ (@def:prsp-spectrum). Các tập đóng của nó là các tập $V(I)$ gồm các iđêan nguyên tố chứa một iđêan $I$ (@def:prsp-zariski, @prop:prsp-closed-sets). Các iđêan căn ứng với các tập đóng (@thm:prsp-correspondence). Một ánh xạ vành $A \to B$ cho một ánh xạ liên tục $\operatorname{Spec} B \to \operatorname{Spec} A$ (@prop:prsp-functorial). Mọi phủ mở của $\operatorname{Spec} A$ có một phủ con hữu hạn (@prop:prsp-quasi-compact). Các tập con vừa mở vừa đóng ứng với các phần tử lũy đẳng của $A$ (@prop:prsp-idempotents). Các iđêan nguyên tố của $\mathbb{Z}[x]$ có bốn loại: $(0)$, $(p)$, $(f)$ và $(p, g)$ (@exr:prsp-dim-zx). Ở đây $p$ là một số nguyên tố, $f$ là nguyên thủy và bất khả quy với bậc dương, còn $g$ là monic và bất khả quy modulo $p$.

**Điểm tổng quát và thành phần.** Các tập đóng bất khả quy là các tập $V(\mathfrak{p})$, và $\mathfrak{p}$ là điểm tổng quát duy nhất của $V(\mathfrak{p})$ (@def:prsp-generic-point, @thm:prsp-irreducible). Mọi iđêan nguyên tố chứa một iđêan nguyên tố tối tiểu (@prop:prsp-minimal-exist), và các iđêan nguyên tố tối tiểu ứng với các thành phần bất khả quy (@cor:prsp-minimal-components). Phổ của một vành Noether có hữu hạn thành phần (@prop:prsp-noetherian-space, @thm:prsp-components).

**Địa phương hóa.** $A_f$ là vành các phân thức $a/f^n$ (@def:lclz-away), và nó đẳng cấu với $A[x]/(fx - 1)$ (@prop:lclz-away-quotient). Với một iđêan nguyên tố $\mathfrak{p}$, $A_{\mathfrak{p}}$ là vành địa phương các phân thức $a/s$ với $s \notin \mathfrak{p}$ (@def:lclz-at-prime, @prop:lclz-local). Một ánh xạ từ $A$ gửi các mẫu số đến các đơn vị thì mở rộng theo đúng một cách lên các phân thức (@thm:lclz-universal). Các iđêan nguyên tố của $S^{-1}A$ là các iđêan nguyên tố của $A$ không giao với $S$ (@thm:lclz-prime-correspondence). Chương 2 đọc $A_f$ như các hàm trên $D(f)$, và $A_{\mathfrak{p}}$ như một thớ của bó.

**Các câu hỏi địa phương.** Địa phương hóa là khớp (@prop:injf-localization-exact). Nó giao hoán với thương, và với tổng và giao của hai môđun con (@prop:lclz-operations). Một môđun bằng $0$, một ánh xạ là đơn ánh hay toàn ánh, và một dãy là khớp ngay khi điều đó đúng tại mọi iđêan tối đại (@prop:lclz-exact-local). Một vành là rút gọn đúng khi mọi vành địa phương của nó là rút gọn (@prop:lclz-reduced-local).

**Trường thặng dư và thớ của một ánh xạ.** Trường thặng dư của một iđêan nguyên tố là $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$ (@def:lclz-residue-field). Với một ánh xạ vành $A \to B$, các iđêan nguyên tố của $B$ trên $\mathfrak{p}$ là các iđêan nguyên tố của $B \otimes_A k(\mathfrak{p})$ (@thm:lclz-fibre). Chương 2 gọi trường này là $\kappa(x)$, và Chương 4 làm cho thớ thành một lược đồ.

**Các vành có ít iđêan nguyên tố.** Một đại số hữu hạn chiều trên một trường là vành Artin (@prop:nart-finite-algebra), và một vành Artin là tích của các vành địa phương Artin (@thm:nart-structure). Với các iđêan đôi một nguyên tố cùng nhau, định lý phần dư Trung Hoa viết một vành thương thành một tích (@thm:rcrt-crt). Chương 2 dùng chúng để tìm phổ của các vành hữu hạn.

**Tương đương và hàm tử liên hợp.** Một hàm tử là một tương đương phạm trù đúng khi nó đầy đủ và trung thành và mỗi vật đẳng cấu với một vật trong ảnh của nó (@thm:eqv-criterion). Nó giữ các đẳng cấu, các đơn cấu, và các vật đầu và vật cuối (@prop:eqv-preserves). Một tương đương đối ngẫu đảo chiều các mũi tên (@def:eqv-dual). Hai liên hợp trái của một hàm tử đẳng cấu với nhau theo đúng một cách tôn trọng các đơn vị của liên hợp (@def:adj-adjunction, @thm:adj-unique). Với các hàm tử cộng tính giữa các phạm trù abel, một liên hợp trái là khớp phải và một liên hợp phải là khớp trái (@prop:abc-adjoint-exact). Chương 2 chứng minh rằng các vành và các lược đồ afin là tương đương đối ngẫu.

**Từ điển của một đa tạp afin.** Trên một trường đóng đại số, các điểm của một đa tạp afin $X$ là các iđêan tối đại của $k[X]$ (@thm:avar-dictionary). Vậy $X$ là không gian các điểm đóng của $\operatorname{Spec} k[X]$ (@prop:avar-closed-points). Các ánh xạ đa thức $X \to Y$ ứng với các đồng cấu $k$-đại số $k[Y] \to k[X]$ (@thm:avar-pullback). Với một đa tạp tựa xạ ảnh $X$, vành các hàm chính quy trên $X$ thay cho $k[X]$ (@prop:mrat-to-affine). Chương 2 chứng minh điều này cho các ánh xạ từ một không gian vành địa phương bất kỳ đến một lược đồ afin.

## Dùng từ Chương 3 trở đi

**Không gian xạ ảnh trên một trường.** Các điểm của $\mathbb{P}^n$ là các đường thẳng qua gốc của $k^{n + 1}$ (@def:pvar-space), và $\mathbb{P}^n$ được phủ bởi $n + 1$ mảnh afin chuẩn (@def:pvar-piece). Trên một trường có $q$ phần tử nó có $1 + q + \dots + q^n$ điểm (@prop:pvar-count-space). Chương 3 dán cùng các mảnh đó trên một vành bất kỳ.

**Đa tạp như các không gian được dán.** Một không gian với các hàm có một vành các hàm đến $k$ trên mỗi tập mở (@def:vspc-space). Các đa tạp afin được dán thành các tiền đa tạp (@def:vspc-prevariety, @thm:vspc-gluing). Một đa tạp là một tiền đa tạp có đường chéo đóng (@def:vspc-variety). Chương 3 biến một đa tạp thành một lược đồ, và Chương 6 trở lại điều kiện về đường chéo.

**Các điểm đóng của các đại số kiểu hữu hạn.** Một trường được sinh như một đại số trên $k$ bởi hữu hạn phần tử là một mở rộng hữu hạn của $k$ (@thm:nlst-zariski). Vậy mỗi iđêan tối đại của một đại số afin trên $k$ có trường thặng dư hữu hạn trên $k$ (@prop:nlst-residue-fields). Trong một đại số như vậy, và trong một đại số kiểu hữu hạn trên $\mathbb{Z}$, mỗi iđêan nguyên tố là một giao của các iđêan tối đại (@prop:nlst-jacobson). Trong trường hợp thứ hai, các trường thặng dư của các iđêan tối đại là hữu hạn (@prop:nlst-z-residue).

## Dùng từ Chương 4 trở đi

**Tích thớ.** Một tích thớ của $X \to Z$ và $Y \to Z$ là một vật $P$ trên cả hai, mà mỗi vật khác như vậy phân tích qua nó theo đúng một cách (@def:lim-pullback). Hai hình vuông tích thớ đặt cạnh nhau tạo thành một hình chữ nhật tích thớ (@prop:lim-pasting). Khi $Z$ là một vật cuối, tức là mỗi vật có đúng một cấu xạ đến nó (@def:lim-terminal), tích thớ chính là tích. Một tích thớ của các lược đồ là một tích thớ trong phạm trù các lược đồ.

**Tích tensor của các đại số.** Tích tensor của hai $R$-đại số là một $R$-đại số. Với $A$, $B$ và $C$ giao hoán, hai ánh xạ $R$-đại số $A \to C$ và $B \to C$ đến từ đúng một ánh xạ $A \otimes_R B \to C$ (@thm:tnsm-algebra). Vành $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ là $\mathbb{C} \times \mathbb{C}$ (@prop:tnsm-cc), nên một tích của hai điểm có thể có hai điểm. Hàm tử $M \otimes_R -$ là khớp phải (@thm:tnsm-right-exact).

**Hàm tử biểu diễn được.** Một hàm tử biểu diễn được khi nó đẳng cấu với $\operatorname{Hom}(-, A)$ hoặc với $\operatorname{Hom}(A, -)$ cho một vật $A$ (@def:yon-representable). Theo bổ đề Yoneda, các phép biến đổi tự nhiên từ $\operatorname{Hom}(-, X)$ đến $F$ là các phần tử của $F(X)$ (@thm:yon-lemma). Vậy ta biết một vật khi biết mọi ánh xạ đến nó (@cor:yon-iso). Một biểu diễn cũng chính là một phần tử phổ dụng (@def:yon-universal-element, @prop:yon-universal). Chương 4 dùng điều này cho các ánh xạ đến một tích thớ, và Chương 12 xây dựng một lý thuyết trên đó.

**Tích của các không gian xạ ảnh.** Phép nhúng Segre làm cho $\mathbb{P}^n \times \mathbb{P}^m$ thành một đa tạp xạ ảnh (@prop:mrat-segre). Chương 7 chứng minh điều này trên một cơ sở bất kỳ.
