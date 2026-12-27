---
title: "Biểu diễn của một nhóm đối xứng với t điểm"
source: content/F14-monoidal-categories/12-deligne-theorem/06-dlgn-partitions.md
source_hash: "26fbf5c1"
translator: agent
reviewed_by: ""
---

Cho $S_n$ tác động lên $V = K^n$ bằng cách hoán vị cơ sở $v_1, \dots, v_n$. Những ánh xạ tuyến tính $V \otimes V \to V$ nào giao hoán với tác động này? Các hệ số $a_{ij, k}$ của một ánh xạ như thế không đổi trên các quỹ đạo của $S_n$ trong tập các bộ ba $(i, j, k)$. Một quỹ đạo được xác định bởi những vị trí mà ở đó bộ ba có các số bằng nhau. Với ba vị trí có 5 trường hợp: cả ba số bằng nhau, đúng hai số bằng nhau theo 3 cách, không có hai số nào bằng nhau. Trường hợp cuối cần $n \geq 3$.

Vậy các ánh xạ giữa các lũy thừa tensor của $V$ được mô tả bằng các phân hoạch của các tập hữu hạn, và $n$ chỉ xuất hiện theo hai cách. Số $n$ đếm các màu, và nó chặn số các khối. Ta giữ lại các phân hoạch và thay $n$ bằng một vô hướng.

## Biểu đồ phân hoạch

Một *biểu đồ phân hoạch* $\pi$ từ $k$ đến $l$ là một phân hoạch của một tập hợp gồm $k$ điểm trên và $l$ điểm dưới thành các khối. Hình vẽ nối các điểm của cùng một khối bằng các sợi, và nối những điểm nào của khối với nhau thì không quan trọng. Cho $\sigma$ là một biểu đồ từ $l$ đến $m$. Ta đặt $\sigma$ bên dưới $\pi$ và ghép hai biểu đồ tại $l$ điểm ở giữa. Các thành phần có điểm ngoài cho ta một biểu đồ $\sigma \cdot \pi$ từ $k$ đến $m$. Các thành phần khác chỉ có các điểm ở giữa. Chúng *bị mất*, và $\operatorname{lost}(\sigma, \pi)$ là số các thành phần bị mất (@fig:dlgn-partitions).

::: figure fig:dlgn-partitions {fig=f14-dlgn-partitions width=0.95}
Hợp thành của $\pi$ từ 3 đến 4 và $\sigma$ từ 4 đến 2. Thành phần vẽ bằng nét đứt không có điểm ngoài. Thành phần này bị mất và cho ta nhân tử $t$.
:::

::: definition def:dlgn-partition-category (Phạm trù phân hoạch)
Cho $K$ là một trường và $t \in K$. Trong *phạm trù phân hoạch* $\mathsf{Par}(t)$, các vật là các số $0, 1, 2, \dots$, và $\operatorname{Hom}(k, l)$ là không gian vectơ có cơ sở là các biểu đồ phân hoạch từ $k$ đến $l$. Phép hợp thành là song tuyến tính với
$$ \sigma \circ \pi = t^{\operatorname{lost}(\sigma, \pi)} \; \sigma \cdot \pi . $$ {#eq:dlgn-partition-composite}
Tích tensor là $k \otimes l = k + l$, với các biểu đồ đặt cạnh nhau.
:::

Trong một chồng gồm ba biểu đồ, cả hai cách hợp thành đều cho ta cùng một biểu đồ ngoài, và cả hai đều đếm mỗi thành phần không có điểm ngoài đúng một lần. Vậy phép hợp thành có tính kết hợp. Một hoán vị của $n$ điểm là một biểu đồ có $n$ khối, và các biểu đồ này cho ta một phép đối xứng. Hai biểu đồ gồm một khối trên hai điểm, cả hai điểm ở trên hoặc cả hai điểm ở dưới, thỏa mãn các đẳng thức zigzag, nên mỗi vật là vật đối ngẫu của chính nó. Biểu đồ khép kín của vật $1$ là một thành phần bị mất, vì thế $\dim 1 = t$. Chương trình tìm các thành phần như sau: với mỗi điểm ở giữa $m$, chương trình ghép một khối của `b` với một khối của `a`.

```go file=examples/F14/partitions/partitions.go region=mul
low := b.Blocks()
for m := range b.Down {
    parent[find(b.Block[b.Up+m])] = find(low + a.Block[m])
}
```

::: definition def:dlgn-deligne-category (Phạm trù Deligne)
Cho $K$ có đặc số 0 và cho $t \in K$. **Phạm trù Deligne** (Deligne category) $\operatorname{Rep}(S_t)$ là bao $\operatorname{Kar}(\mathsf{Par}(t)^{\oplus})$ của @prop:cody-linear. Ta viết $X$ cho vật $1$.
:::

Tích tensor, phép đối xứng và các vật đối ngẫu mở rộng được lên các tổng và lên ảnh của các lũy đẳng. Vậy $\operatorname{Rep}(S_t)$ là một phạm trù monoidal tuyến tính đóng compact trên $K$. Phạm trù này có $\operatorname{End}(I) = K$, vì có đúng một phân hoạch của tập không có điểm nào, và $\dim X = t$. Mỗi vật là một hạng tử trực tiếp của một tổng hữu hạn các lũy thừa $X^{\otimes k}$. Không có nhóm $S_t$ nào, chỉ có phạm trù này.

::: example ex:dlgn-standard (Các hạng tử đầu tiên)
Đại số $\operatorname{End}(X)$ có cơ sở $1, e$, trong đó $e$ có hai khối, mỗi khối một điểm. Trong $e \circ e$ có một thành phần bị mất, nên $e^2 = t e$. Giả sử $t \neq 0$. Khi đó $\frac{1}{t} e$ là một lũy đẳng phân tích qua $I$, và $X \cong I \oplus X'$ với $\dim X' = t - 1$. Với $t = n$, đây là phân tích của $K^n$ thành các vectơ hằng và các vectơ có tổng tọa độ bằng $0$. Với $t = 0$, ta có $e^2 = 0$, và $X$ không tách ra.
:::

## Tại một số tự nhiên

Cho $V = K^n$. Một *cách tô màu* các điểm của một biểu đồ gán cho mỗi điểm một trong các số $1, \dots, n$. Ma trận $F(\pi)$ của một ánh xạ tuyến tính $V^{\otimes k} \to V^{\otimes l}$ có các hàng được đánh số bởi các cách tô màu các điểm dưới, và các cột được đánh số bởi các cách tô màu các điểm trên. Hệ số là $1$ nếu cách tô màu của cả $k + l$ điểm không đổi trên mỗi khối của $\pi$, và là $0$ trong trường hợp còn lại.

::: theorem thm:dlgn-partition-functor (Biểu đồ phân hoạch và nhóm đối xứng)
Cho $K$ là một trường, cho $n \geq 0$, và cho $t$ là ảnh của $n$ trong $K$.

1. Khi đó $k \mapsto V^{\otimes k}$, $\pi \mapsto F(\pi)$ là một hàm tử monoidal mạnh, đối xứng và $K$-tuyến tính từ $\mathsf{Par}(t)$ đến $\operatorname{Rep}_K(S_n)$.
2. Hàm tử này đầy đủ: mỗi ánh xạ $V^{\otimes k} \to V^{\otimes l}$ giữa các biểu diễn của $S_n$ là một tổ hợp tuyến tính của các ma trận $F(\pi)$.
3. Không gian $\operatorname{Hom}(k, l)$ có một cơ sở $(x_\pi)$, đánh số bởi các biểu đồ phân hoạch, sao cho các $x_\pi$ với nhiều hơn $n$ khối là một cơ sở của hạt nhân của $F$. Vậy $F$ là đơn ánh trên $\operatorname{Hom}(k, l)$ khi và chỉ khi $k + l \leq n$.
:::

::: proof
*Phần 1.* Hệ số của $F(\sigma) F(\pi)$ tại một cách tô màu các điểm ngoài là số cách tô màu các điểm ở giữa sao cho mỗi thành phần của chồng biểu đồ có một màu. Nếu cách tô màu các điểm ngoài không phải là hằng trên một khối nào đó của $\sigma \cdot \pi$ thì không có cách nào. Trong trường hợp còn lại, các điểm ngoài quyết định màu của các thành phần chứa chúng, và mỗi thành phần bị mất có $n$ lựa chọn tự do. Vậy $F(\sigma) F(\pi) = n^{\operatorname{lost}(\sigma, \pi)} F(\sigma \cdot \pi)$. Một cách tô màu của hai biểu đồ đặt cạnh nhau không đổi trên các khối khi và chỉ khi cả hai phần của nó đều như thế, nên $F(\pi \otimes \rho) = F(\pi) \otimes F(\rho)$. Biểu đồ của một hoán vị cho ta ma trận hoán vị các nhân tử tensor. Một hoán vị của các màu không làm thay đổi điều kiện đặt lên một cách tô màu, nên $F(\pi)$ giao hoán với $S_n$.

*Phần 2.* *Mẫu* của một cách tô màu $k + l$ điểm là phân hoạch trong đó hai điểm thuộc cùng một khối nếu chúng có cùng màu. Mẫu này có nhiều nhất $n$ khối, và mỗi phân hoạch có nhiều nhất $n$ khối đều là một mẫu. Hai cách tô màu thuộc cùng một quỹ đạo của $S_n$ khi và chỉ khi chúng có cùng mẫu. Với một phân hoạch $\mu$, gọi $M_\mu$ là ma trận có hệ số $1$ tại các cách tô màu có mẫu $\mu$ và hệ số $0$ ở mọi chỗ khác. Ma trận này là $0$ nếu $\mu$ có nhiều hơn $n$ khối. Các $M_\mu$ còn lại là một cơ sở của không gian các ánh xạ giao hoán với $S_n$, vì các hệ số của một ánh xạ như thế không đổi trên các quỹ đạo.

Ta viết $\mu \geq \pi$ nếu mỗi khối của $\pi$ là tập con của một khối của $\mu$. Một cách tô màu không đổi trên các khối của $\pi$ khi và chỉ khi mẫu $\mu$ của nó thỏa mãn $\mu \geq \pi$. Vậy
$$ F(\pi) = \sum_{\mu \geq \pi} M_\mu . $$ {#eq:dlgn-patterns}
Trong $\operatorname{Hom}(k, l)$, ta định nghĩa $x_\pi$ bằng $x_\pi = \pi - \sum_{\mu > \pi} x_\mu$, trước hết cho phân hoạch có một khối rồi đến các phân hoạch mịn hơn. Bằng quy nạp, $x_\pi$ là $\pi$ cộng với một tổ hợp của các biểu đồ $\mu > \pi$, nên các $x_\pi$ là một cơ sở. Lại bằng quy nạp, @eq:dlgn-patterns cho ta $F(x_\pi) = M_\pi$. Vậy mỗi $M_\pi$ thuộc ảnh của $F$, và đó là phần 2.

*Phần 3.* Ánh xạ $F$ gửi các $x_\pi$ có nhiều nhất $n$ khối tới một cơ sở của ảnh của $F$, và gửi các $x_\pi$ còn lại tới $0$. Vậy các $x_\pi$ còn lại là một cơ sở của hạt nhân. Có một phân hoạch của $k + l$ điểm với nhiều hơn $n$ khối khi và chỉ khi $k + l > n$.
:::

Với $k = l = 2$, @fig:dlgn-ranks đếm các biểu đồ có nhiều nhất $n$ khối.

::: figure fig:dlgn-ranks {fig=f14-dlgn-ranks width=0.95}
Mười lăm biểu đồ phân hoạch từ 2 đến 2, xếp thành các nhóm có 1, 2, 3 và 4 khối. Dấu ngoặc ứng với $n$ kết thúc sau biểu đồ cuối cùng có nhiều nhất $n$ khối. Số ghi ở dấu ngoặc là số chiều của không gian các tự đồng cấu của $V \otimes V$ giao hoán với $S_n$.
:::

Với $n = 1$ và $k = l = 1$, hạt nhân có cơ sở $x_e = e - 1$: trên một đường thẳng, hai biểu đồ của @ex:dlgn-standard có cùng ma trận $(1)$.

::: corollary cor:dlgn-interpolation (Từ phạm trù Deligne đến các biểu diễn)
Cho $K$ có đặc số 0. Với $t = n$, hàm tử $F$ mở rộng thành một hàm tử monoidal mạnh, đối xứng và $K$-tuyến tính $\operatorname{Rep}(S_t) \to \operatorname{Rep}_K(S_n)$. Hàm tử này đầy đủ, và mỗi biểu diễn hữu hạn chiều đẳng cấu với một ảnh của hàm tử này.
:::

::: proof
Trong $\operatorname{Rep}_K(S_n)$ có các tổng trực tiếp và mỗi lũy đẳng chẻ ra, nên $F$ mở rộng được theo @prop:cody-linear. Với hai lũy đẳng $d$ trên $Y$ và $d'$ trên $Y'$, một ánh xạ từ ảnh của $F(d)$ đến ảnh của $F(d')$ là một ánh xạ $F(d') \, h \, F(d)$. Ở đây $h = F(h')$ với một $h'$ nào đó, theo phần 2 của định lý áp dụng cho từng hạng tử. Vậy hàm tử mở rộng này đầy đủ.

Các vectơ $v_{w(1)} \otimes \dots \otimes v_{w(n)}$ với $w \in S_n$ là một phần của cơ sở của $V^{\otimes n}$ mà $S_n$ hoán vị, và chúng sinh ra một bản sao của $K[S_n]$. Vậy $K[S_n]$ là một hạng tử trực tiếp của $V^{\otimes n}$. Mỗi biểu diễn $W$ là một thương của một $K[S_n]^m$ nào đó, và theo @thm:rphf-maschke, $W$ là một hạng tử trực tiếp. Vậy $W$ là ảnh của một lũy đẳng $F(a)$, với $a \in \operatorname{End}(Y)$ và $Y = (X^{\otimes n})^m$. Ta cần một lũy đẳng thay cho $a$. Đại số $K[a]$ hữu hạn chiều, nên nó là một tích hữu hạn của các đại số địa phương $A_i$. Đại số $K[F(a)]$ là tích của các thương của các $A_i$, và mỗi thương là $0$ hoặc là địa phương. Các lũy đẳng của một tích các đại số địa phương là các vectơ có các thành phần là $0$ hoặc $1$, nên $F(a)$ là ảnh của một lũy đẳng như thế của $K[a]$.
:::

## Không có hàm tử đến các siêu không gian

Với những $t$ nào thì $\operatorname{Rep}(S_t)$ có thể đến từ một nhóm hoặc một siêu nhóm? Tại một số tự nhiên, phạm trù này có một hàm tử với hạt nhân lớn đến các không gian. Tại các giá trị khác, ta cần thêm một kết quả nữa.

::: theorem thm:dlgn-generic (Deligne)
Cho $K$ là một trường có đặc số 0, và cho $t \in K$ không phải là số tự nhiên. Khi đó $\operatorname{Rep}(S_t)$ là một phạm trù abel và nửa đơn.
:::

Định lý được phát biểu ở đây không kèm chứng minh [@deligne2007, Định lý 2.18], xem thêm [@comesostrik2011].

::: proposition prop:dlgn-no-fibre (Phạm trù Deligne không có hàm tử đến các siêu không gian)
Theo @thm:dlgn-generic, định lý mà ta phát biểu không kèm chứng minh, các khẳng định sau đúng. Cho $K$ là một trường có đặc số 0, và cho $t \in K$ không phải là số tự nhiên.

1. Không có hàm tử monoidal mạnh, đối xứng và $K$-tuyến tính nào từ $\operatorname{Rep}(S_t)$ đến phạm trù $\mathsf{sVect}_K$ các siêu không gian hữu hạn chiều.
2. Không có hàm tử Schur nào triệt tiêu $X$, và $\operatorname{length}(X^{\otimes n}) \geq \sqrt{n!}$ với mọi $n$. Vậy $X$ không có tăng trưởng vừa phải.
:::

::: proof
*Phần 1, nếu $t$ không phải là số nguyên.* Một hàm tử monoidal mạnh $F$ bảo toàn các vật đối ngẫu (@prop:rgpv-functor-dual). Nếu $F$ đối xứng thì $F$ bảo toàn các vết, vì @eq:rgpv-symmetric-trace chỉ chứa các vật đối ngẫu và phép đối xứng. Vậy $\dim F(X) = t$. Nhưng số chiều của một siêu không gian là một số nguyên $p - q$. Trường hợp này không dùng @thm:dlgn-generic.

*Phần 1, nếu $t$ là một số nguyên âm.* Trong một phạm trù nửa đơn, mỗi dãy khớp ngắn đều chẻ ra, nên mỗi hàm tử cộng tính là khớp. Giả sử có một hàm tử $F$ như thế. Ta quên phân bậc và được một hàm tử monoidal mạnh và khớp đến $\mathsf{Vect}_K$. Hàm tử này trung thành theo @cor:rgpv-faithful. Gọi $N$ là số vectơ cơ sở của $F(X)$, kể cả chẵn lẫn lẻ. Khi đó
$$ \dim \operatorname{End}(X^{\otimes n}) \leq \dim \operatorname{End}_K(F(X)^{\otimes n}) = N^{2n} . $$
Vế trái là số phân hoạch của $2n$ điểm. Các biểu đồ của các hoán vị nằm trong số đó, nên vế trái ít nhất là $n!$. Nhưng $n! \leq N^{2n}$ là sai với $n$ lớn, như ta đã thấy trong chứng minh của @prop:dlgn-growth-schur.

*Phần 2.* Các hoán vị khác nhau của $n$ điểm là các biểu đồ phân hoạch khác nhau, và các biểu đồ là một cơ sở của $\operatorname{End}(X^{\otimes n})$. Vậy đồng cấu $P \colon K[S_n] \to \operatorname{End}(X^{\otimes n})$ là đơn ánh. Do đó $P(e_\lambda) \neq 0$ và $S_\lambda(X) \neq 0$ với mỗi $\lambda$. Theo @thm:dlgn-generic, phạm trù này là phạm trù abel, nên phần 1 của @prop:dlgn-growth-schur cho ta cận dưới, và phần 2 của mệnh đề ấy cho ta khẳng định cuối.
:::

Với $t = -1$, vật $X$ có cùng số chiều với đường thẳng lẻ. Nhưng bình phương đối xứng của đường thẳng lẻ là $0$, còn $X$ thì không bị hàm tử Schur nào triệt tiêu. Vậy từ số chiều ta không thể thấy một phạm trù có đến từ một siêu nhóm hay không.

::: check chk:dlgn-partitions
1. Có bao nhiêu biểu đồ phân hoạch từ 2 đến 1? Với $n = 2$, hàm tử $F$ triệt tiêu $x_\pi$ nào trong số đó?
2. Gọi $b$ là biểu đồ từ 2 đến 2 có hai điểm trên thuộc một khối và hai điểm dưới thuộc khối kia. Tính $b \circ b$. Với những $t$ nào thì có một bội khác $0$ của $b$ là một lũy đẳng?
3. Tại $t = 3$, phạm trù $\operatorname{Rep}(S_t)$ có một hàm tử đến các không gian. Bước nào trong chứng minh của @prop:dlgn-no-fibre không còn đúng ở đó?
:::
