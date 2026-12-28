---
title: "Đối giới hạn lọc trên một không gian Noether"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/04-shfc-noetherian.md
source_hash: "01eb24fc"
translator: agent
reviewed_by: ""
---

Nhiều bó là hợp của các mảnh nhỏ. Một [[quasi-coherent-sheaf|bó tựa mạch lạc]] trên một lược đồ Noether là hợp của các môđun con mạch lạc của nó, và mọi bó nhóm abel là hợp của các bó con sinh bởi hữu hạn lát cắt. Có thể tính đối đồng điều của hợp từ các mảnh hay không? Trên một [[noetherian-space|không gian Noether]], bạn làm được điều đó. Chứng minh cần một giải thức là một hàm tử.

## Một giải thức không cần lựa chọn

Một giải thức nội xạ cần đến các lựa chọn. Godement đã tìm ra một giải thức nhão không cần một lựa chọn nào [@godement1958].

Với một bó $\mathcal{F}$ trên một không gian $X$, **bó các lát cắt không liên tục** $\mathcal{C}^0(\mathcal{F})$ có các lát cắt
$$ \mathcal{C}^0(\mathcal{F})(V) = \prod_{x \in V} \mathcal{F}_x , $$ {#eq:shfc-discontinuous}
và các ánh xạ thu hẹp quên các nhân tử nằm ngoài tập nhỏ hơn. Một lát cắt trên $V$ là một họ mầm bất kỳ, mỗi điểm của $V$ một mầm, không có điều kiện nào giữa các điểm khác nhau. Theo ký hiệu của Mục 1.2, bó này là $\prod_{x \in X} x_\ast\mathcal{F}_x$. Một lát cắt $s \in \mathcal{F}(V)$ cho ta họ $(s_x)_{x \in V}$ các mầm của nó. Đó là một cấu xạ $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$, và cấu xạ này là một đơn cấu vì một lát cắt có mọi mầm bằng $0$ thì bằng $0$.

Bây giờ ta lặp lại bước này. Gọi $\mathcal{Z}^1$ là đối hạt nhân của $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$, và đặt $\mathcal{C}^1(\mathcal{F}) = \mathcal{C}^0(\mathcal{Z}^1)$. Gọi $\mathcal{Z}^2$ là đối hạt nhân của $\mathcal{Z}^1 \to \mathcal{C}^1(\mathcal{F})$, và cứ thế tiếp tục. Kết quả là *giải thức Godement*
$$ 0 \to \mathcal{F} \to \mathcal{C}^0(\mathcal{F}) \to \mathcal{C}^1(\mathcal{F}) \to \mathcal{C}^2(\mathcal{F}) \to \cdots . $$ {#eq:shfc-godement}

::: proposition prop:shfc-godement (Giải thức Godement) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{F}$ là một bó nhóm abel trên một không gian $X$.

1. Dãy @eq:shfc-godement là khớp, và mọi $\mathcal{C}^n(\mathcal{F})$ là nhão. Vậy $H^i(X, \mathcal{F})$ là đối đồng điều của phức $\Gamma(X, \mathcal{C}^\bullet(\mathcal{F}))$ ở bậc $i$.
2. Một cấu xạ $\mathcal{F} \to \mathcal{G}$ cảm sinh một cấu xạ phức $\mathcal{C}^\bullet(\mathcal{F}) \to \mathcal{C}^\bullet(\mathcal{G})$, và đây là một hàm tử. Hàm tử này là khớp: một dãy khớp ngắn các bó cho ta một dãy khớp ngắn các $\mathcal{C}^n$ với mỗi $n$.
3. Nếu $\mathcal{F}$ là một môđun trên một bó vành $\mathcal{O}_X$ thì các $\mathcal{C}^n(\mathcal{F})$ là các $\mathcal{O}_X$-môđun và các ánh xạ là tuyến tính.
:::

::: proof

1. Dãy là khớp theo cách xây dựng, vì mỗi $\mathcal{Z}^n \to \mathcal{C}^n(\mathcal{F})$ là một đơn cấu với đối hạt nhân $\mathcal{Z}^{n+1}$. Với $U \subseteq V$, phép chiếu $\prod_{x \in V} \to \prod_{x \in U}$ là toàn ánh. Vậy các bó dạng $\mathcal{C}^0(\mathcal{G})$ là nhão, và ta áp dụng được @thm:drvf-flasque.
2. Một cấu xạ tác động trên các mầm, nên $\mathcal{C}^0$ là một hàm tử và $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$ là tự nhiên. Do đó đối hạt nhân $\mathcal{Z}^1$ là một hàm tử, và ta lặp lại bước này. Cho $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ là một dãy khớp. Khi đó các thớ của các bó tạo thành các dãy khớp, và các tích của những thớ này trên các điểm của $V$ cũng vậy. Vậy $\mathcal{C}^0$ là khớp trên mỗi tập mở. Theo bổ đề chín, áp dụng trên các thớ, các đối hạt nhân $\mathcal{Z}^1$ cũng tạo thành một dãy khớp. Phép quy nạp theo $n$ cho ta khẳng định.
3. Một hàm trên $V$ tác động trên $\mathcal{F}_x$ qua mầm của nó tại $x$. Mọi phép xây dựng đều giữ tác động này.
:::

Bó $\mathcal{C}^0(\mathcal{F})$ quá lớn để tính bằng tay. Nó phục vụ các chứng minh. Trên một không gian hữu hạn, bó này đủ nhỏ cho một chương trình, và chương trình của chương này dùng nó.

## Đối giới hạn của các bó

Cho $J$ là một phạm trù lọc nhỏ và $j \mapsto \mathcal{F}_j$ là một hàm tử từ $J$ đến các bó trên $X$. Đối giới hạn $\operatorname{colim} \mathcal{F}_j$ trong phạm trù các bó là bó hóa của tiền bó $V \mapsto \operatorname{colim} \mathcal{F}_j(V)$. Trên một không gian Noether, bước thứ hai này không làm thay đổi gì.

::: lemma lem:shfc-colimit-sheaf (Đối giới hạn đã là một bó) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $X$ là một không gian Noether, $J$ là một phạm trù lọc nhỏ và $j \mapsto \mathcal{F}_j$ là một hàm tử đến các bó nhóm abel trên $X$.

1. Tiền bó $P(V) = \operatorname{colim} \mathcal{F}_j(V)$ là một bó. Vậy $(\operatorname{colim} \mathcal{F}_j)(V) = \operatorname{colim} \mathcal{F}_j(V)$ với mỗi tập mở $V$.
2. Nếu mọi $\mathcal{F}_j$ là nhão thì $\operatorname{colim} \mathcal{F}_j$ là nhão.
:::

::: proof

1. *Các phủ hữu hạn.* Cho $V = V_1 \cup \dots \cup V_n$ là một phủ mở với $n \geq 0$. Điều kiện bó của $\mathcal{F}_j$ nói rằng dãy
$$ 0 \to \mathcal{F}_j(V) \to \bigoplus_{a} \mathcal{F}_j(V_a) \to \bigoplus_{a < b} \mathcal{F}_j(V_a \cap V_b) $$ {#eq:shfc-finite-cover}
là khớp, trong đó ánh xạ cuối cùng là $(s_a) \mapsto (s_b - s_a)$. Các tích là hữu hạn, nên chúng là các tổng trực tiếp và giao hoán với đối giới hạn. Các đối giới hạn lọc của các nhóm là khớp (@prop:lexh-filtered). Vậy cùng dãy đó với $P$ là khớp, và $P$ thỏa mãn điều kiện bó đối với các phủ hữu hạn. Trường hợp $n = 0$ cho ta $P(\varnothing) = 0$.

   *Mọi phủ.* Cho $V = \bigcup_{a \in A} V_a$. Mỗi tập con mở của một không gian Noether là tựa compact, nên có một tập hữu hạn $A_0 \subseteq A$ với $V = \bigcup_{a \in A_0} V_a$. Một lát cắt của $P$ trên $V$ mà bằng $0$ trên mọi $V_a$ thì bằng $0$, theo trường hợp của phủ ứng với $A_0$. Cho các $s_a \in P(V_a)$ trùng nhau trên mọi phần giao. Theo trường hợp hữu hạn, có một $s \in P(V)$ sao cho $s|_{V_a} = s_a$ với mọi $a \in A_0$. Cho $b \in A$. Trên mỗi $V_b \cap V_a$ với $a \in A_0$, các lát cắt $s|_{V_b}$ và $s_b$ đều trùng với $s_a$. Các tập này tạo thành một phủ hữu hạn của $V_b$, nên $s|_{V_b} = s_b$.
2. Một đối giới hạn lọc của các toàn ánh $\mathcal{F}_j(X) \to \mathcal{F}_j(U)$ là một toàn ánh. Theo phần 1, đó là ánh xạ thu hẹp của đối giới hạn.
:::

::: theorem thm:shfc-colimit (Đối đồng điều và đối giới hạn lọc) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $X$ là một không gian Noether, $J$ là một phạm trù lọc nhỏ và $j \mapsto \mathcal{F}_j$ là một hàm tử đến các bó nhóm abel trên $X$. Với mọi $i \geq 0$, ánh xạ chính tắc
$$ \operatorname{colim} H^i(X, \mathcal{F}_j) \to H^i(X, \operatorname{colim} \mathcal{F}_j) $$ {#eq:shfc-colimit}
là một đẳng cấu. Nói riêng, $H^i(X, \bigoplus_a \mathcal{F}_a) = \bigoplus_a H^i(X, \mathcal{F}_a)$ với mọi họ bó.
:::

::: proof
Đặt $\mathcal{F} = \operatorname{colim} \mathcal{F}_j$ và $\mathcal{G}^n = \operatorname{colim} \mathcal{C}^n(\mathcal{F}_j)$. Các $\mathcal{G}^n$ tồn tại vì giải thức Godement là một hàm tử. Chúng là nhão theo @lem:shfc-colimit-sheaf. Dãy $0 \to \mathcal{F} \to \mathcal{G}^0 \to \mathcal{G}^1 \to \cdots$ là khớp, vì trên mỗi tập mở và tại mỗi điểm, các đối giới hạn là các đối giới hạn lọc của các nhóm. Vậy $\mathcal{G}^\bullet$ là một giải thức nhão của $\mathcal{F}$, và
$$ H^i(X, \mathcal{F}) = H^i(\Gamma(X, \mathcal{G}^\bullet)) = H^i(\operatorname{colim} \Gamma(X, \mathcal{C}^\bullet(\mathcal{F}_j))) = \operatorname{colim} H^i(X, \mathcal{F}_j) . $$
Đẳng thức thứ hai là @lem:shfc-colimit-sheaf với $V = X$, và đẳng thức thứ ba là phần 2 của @prop:lexh-filtered. Các cấu xạ giải thức $\mathcal{C}^\bullet(\mathcal{F}_j) \to \mathcal{G}^\bullet$ nằm trên $\mathcal{F}_j \to \mathcal{F}$, nên đẳng cấu này là ánh xạ chính tắc. Một tổng trực tiếp là đối giới hạn lọc của các tổng riêng hữu hạn của nó, và $H^i(X, -)$ giao hoán với các tổng hữu hạn.
:::

::: example ex:shfc-rational-circle (Từ số nguyên đến số hữu tỉ)
Cho $X$ là không gian có bốn điểm của @ex:drvf-finite-circle. Không gian này là Noether, và $H^1(X, \underline{\mathbb{Z}}) = \mathbb{Z}$. Bó hằng $\underline{\mathbb{Z}[1/2]}$ là đối giới hạn của dãy
$$ \underline{\mathbb{Z}} \xrightarrow{\ 2\ } \underline{\mathbb{Z}} \xrightarrow{\ 2\ } \underline{\mathbb{Z}} \xrightarrow{\ 2\ } \cdots . $$ {#eq:shfc-halves}
Phép nhân với $2$ trên bó cho ta phép nhân với $2$ trên $H^1$. Vậy $H^1(X, \underline{\mathbb{Z}[1/2]})$ là đối giới hạn của $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{2} \cdots$, tức là $\mathbb{Z}[1/2]$. Các nhóm $H^0$ cũng có dáng điệu như vậy.
:::

Giả thiết về $X$ là cần thiết. Trên không gian rời rạc vô hạn $\mathbb{N}$, gọi $\mathcal{F}_n$ là bó chọc trời $\mathbb{Z}$ tại $n$. Bó $\bigoplus \mathcal{F}_n$ có thớ $\mathbb{Z}$ tại mỗi điểm, và nhóm các lát cắt toàn cục của nó là tích $\prod_n \mathbb{Z}$. Tổng trực tiếp của các nhóm $\Gamma(\mathbb{N}, \mathcal{F}_n)$ thì nhỏ hơn. Một bài tập chuyển khiếm khuyết này lên $H^1$.

::: check chk:shfc-noetherian

1. Cho $X = \{\eta, s\}$ là không gian của @ex:shfc-two-point và $\mathcal{F} = (A_s \to A_\eta)$. Tính $\mathcal{C}^0(\mathcal{F})$ và $\mathcal{C}^1(\mathcal{F})$ dưới dạng các đồng cấu. Khi nào giải thức dừng ở $\mathcal{C}^0(\mathcal{F})$?
2. Chứng minh của @lem:shfc-colimit-sheaf không còn đúng ở chỗ nào đối với phủ của $\mathbb{N}$ bởi các điểm của nó?
3. Cho $X$ là một không gian Noether và $\mathcal{F}$ là một bó nhóm abel sao cho, với một $i$ nào đó, ta có $H^i(X, \mathcal{F}') = 0$ với mọi bó con $\mathcal{F}' \subseteq \mathcal{F}$ sinh bởi hữu hạn lát cắt. Chỉ ra rằng $H^i(X, \mathcal{F}) = 0$.
:::
