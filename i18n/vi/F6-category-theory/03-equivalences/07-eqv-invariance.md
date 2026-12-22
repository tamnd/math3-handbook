---
title: Một tương đương giữ lại những gì
source: content/F6-category-theory/03-equivalences/07-eqv-invariance.md
source_hash: "0e8f5c00"
translator: agent
reviewed_by: ""
---

Tương đương là khái niệm đúng cho “cùng một phạm trù”. Một tính chất mà một phạm trù có còn một phạm trù tương đương với nó thì không có là một tính chất của cách trình bày các vật, không phải của cấu trúc. Mục này chỉ ra những tính chất nào truyền qua một tương đương, và những tính chất nào không.

## Các tính chất truyền qua

Chương 1 đã định nghĩa đơn cấu và toàn cấu qua các cấu xạ của phạm trù (@def:cat-mono-epi). Một vật $I$ là *vật đầu* khi có đúng một cấu xạ từ nó đến mỗi vật, và là *vật cuối* khi mỗi vật có đúng một cấu xạ đến nó. Trong $\mathsf{Set}$, tập rỗng là vật đầu và mỗi tập một phần tử là vật cuối. Chương 5 nghiên cứu các vật này như các giới hạn.

::: proposition prop:eqv-preserves (Tương đương giữ các tính chất phạm trù)
Cho $F \colon \mathcal{C} \to \mathcal{D}$ là một phần của một tương đương, và cho $f \colon X \to Y$ là một cấu xạ của $\mathcal{C}$.

1. $f$ là một đẳng cấu khi và chỉ khi $F(f)$ là một đẳng cấu.
2. $f$ là một đơn cấu khi và chỉ khi $F(f)$ là một đơn cấu, và điều tương tự đúng với toàn cấu.
3. $X$ là vật đầu trong $\mathcal{C}$ khi và chỉ khi $F(X)$ là vật đầu trong $\mathcal{D}$, và điều tương tự đúng với vật cuối.
:::

::: proof
Theo @thm:eqv-criterion, $F$ đầy đủ và trung thành và mỗi vật của $\mathcal{D}$ đẳng cấu với một $F(W)$ nào đó.

1. Mọi hàm tử đều giữ đẳng cấu (@prop:fnt-preserves-iso), và $F$ phản ánh đẳng cấu theo @lem:eqv-reflect.
2. Cho $F(f)$ là một đơn cấu, và giả sử $f \circ g = f \circ h$. Khi đó $F(f) \circ F(g) = F(f) \circ F(h)$, nên $F(g) = F(h)$, và $g = h$ vì $F$ trung thành. Tiếp theo, cho $f$ là một đơn cấu, và cho $u, v \colon Z \to F(X)$ thỏa $F(f) \circ u = F(f) \circ v$. Lấy một đẳng cấu $\varphi \colon F(W) \to Z$. Vì $F$ đầy, $u \circ \varphi = F(g)$ và $v \circ \varphi = F(h)$ với các $g, h \colon W \to X$ nào đó. Khi đó $F(f \circ g) = F(f \circ h)$, nên $f \circ g = f \circ h$ và $g = h$. Vậy $u \circ \varphi = v \circ \varphi$, và $u = v$ vì $\varphi$ là một đẳng cấu. Trường hợp toàn cấu suy ra từ nguyên lý đối ngẫu (@thm:cat-duality), vì $F$ cũng là một tương đương $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$ (@exr:eqv-opposite-equivalence).
3. Với mỗi $W$, ánh xạ $\mathcal{C}(X, W) \to \mathcal{D}(F(X), F(W))$ là một song ánh. Với mỗi vật $Z$ của $\mathcal{D}$ và mỗi đẳng cấu $\varphi \colon F(W) \to Z$, phép hợp thành với $\varphi$ là một song ánh $\mathcal{D}(F(X), F(W)) \to \mathcal{D}(F(X), Z)$. Vậy mọi tập hom này có một phần tử khi mọi tập $\mathcal{C}(X, W)$ có một phần tử, và chiều ngược lại cũng đúng. Trường hợp vật cuối suy ra từ tính đối ngẫu.
:::

::: lean prop:eqv-preserves
:::

Chứng minh của ý 2 dùng cả hai nửa của tiêu chuẩn: tính trung thành cho một chiều, còn tính đầy với các đẳng cấu $\varphi$, cùng với tính trung thành, cho chiều kia.

Cùng chứng minh đó dùng được cho mọi tính chất được định nghĩa qua các cấu xạ và phép hợp thành mà không nhắc đến sự bằng nhau của các vật. Nguyên lý bất biến dưới đây làm cho điều này chính xác. Tích, giới hạn và liên hợp trong các chương sau thuộc loại này, và một tương đương giữ tất cả chúng.

## Các tính chất không truyền qua

Số vật không được giữ. $\mathrm{Mat}_K$ có một tập đếm được các vật, còn $\mathsf{FinVect}_K$ có một lớp thực sự các vật. Tiền thứ tự trên các số nguyên $-2, \dots, 2$ với $x \le y$ khi $|x| \le |y|$ có $5$ vật, và nó tương đương với xích $0 < 1 < 2$ có $3$ vật. Vậy tính chất là phạm trù khung không được giữ, và tính chất là phạm trù nhỏ cũng không được giữ.

Sự bằng nhau của các vật không được giữ. Trong $\mathrm{Mat}_K$, hai vật đẳng cấu thì bằng nhau. Trong $\mathsf{FinVect}_K$, mặt phẳng $K^2$ và không gian các đa thức bậc nhỏ hơn $2$ đẳng cấu với nhau nhưng khác nhau. Vậy phát biểu “các vật đẳng cấu thì bằng nhau” đúng trong phạm trù thứ nhất và sai trong phạm trù thứ hai. Cái truyền qua được là một phát biểu về các vật sai khác đẳng cấu.

Điều này cho một quy tắc làm việc, thường được gọi là nguyên lý bất biến. Một phát biểu về một phạm trù, không thay đổi khi ta thay một vật bằng một vật đẳng cấu với nó, đúng trong một phạm trù khi và chỉ khi nó đúng trong mọi phạm trù tương đương với phạm trù đó. Các định nghĩa tốt trong lý thuyết phạm trù là các phát biểu loại này.

::: check chk:eqv-invariance
1. Tập rỗng có phải là vật đầu trong $\mathsf{FinSet}$ không? Cái gì ứng với nó trong khung của $\mathsf{FinSet}$, và trong $\mathsf{FinBool}$ qua @thm:eqv-boolean?
2. Phạm trù $\mathsf{FinSet}$ có một lớp thực sự các vật. Nó có tương đương với một phạm trù nhỏ không?
3. Hãy nêu một tính chất của một phạm trù được giữ bởi một đẳng cấu phạm trù nhưng không được giữ bởi một tương đương.
:::

## Tương ứng Galois {#sec:eqv-link-a5 link=A5}

Mục này nối chương với A5, và phần còn lại của cuốn sách không phụ thuộc vào nó. Một tập sắp thứ tự bộ phận là một phạm trù, và một đẳng cấu tập sắp thứ tự bộ phận $P^{\mathrm{op}} \cong Q$ là một song ánh $f$ với $x \le y$ khi và chỉ khi $f(y) \le f(x)$. Vậy một song ánh như vậy là một tương đương đối ngẫu giữa các tập sắp thứ tự bộ phận.

Lý thuyết Galois cho một song ánh như vậy. Cho $L/K$ là một mở rộng hữu hạn và $G = \operatorname{Aut}(L/K)$ là nhóm các [[extension-automorphism|tự đẳng cấu]] của nó (A5, @def:splf-automorphism). Một [[intermediate-field|trường trung gian]] $E$ cho nhóm con $\operatorname{Aut}(L/E)$ gồm các phần tử giữ cố định $E$, và một nhóm con $H$ cho trường cố định $L^H$ của nó. Cả hai ánh xạ đều đảo ngược quan hệ bao hàm. Định lý cơ bản của lý thuyết Galois nói rằng với một mở rộng Galois, chúng là các song ánh ngược nhau. Vậy với một mở rộng Galois, [[intermediate-field-lattice|dàn các trường trung gian]] tương đương đối ngẫu với tập sắp thứ tự bộ phận các nhóm con của $G$. @fig:eqv-galois cho thấy trường hợp $L = \mathbb{Q}(\sqrt{2}, \sqrt{3})$ trên $\mathbb{Q}$.

::: figure fig:eqv-galois {fig=f6-eqv-galois width=0.85}
Tương ứng Galois cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ và $G = V_4 = \{1, \sigma, \tau, \sigma\tau\}$, trong đó $\sigma$ đổi dấu $\sqrt 2$ và $\tau$ đổi dấu $\sqrt 3$. Bên trái: năm trường trung gian, với các quan hệ bao hàm đi lên. Bên phải: năm nhóm con, vẽ lộn ngược, với các quan hệ bao hàm đi xuống, sao cho mỗi nhóm con nằm ở vị trí của trường mà nó giữ cố định. Ở đây $\langle \sigma \rangle = \{1, \sigma\}$. Chương trình tính trường cố định của mỗi nhóm con trên cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$, rồi kiểm tra rằng ánh xạ đảo ngược thứ tự và bậc $[L : L^H]$ bằng cấp của $H$.
:::

Với $\mathbb{Q}(\sqrt 2, \sqrt 3)$, các tự đẳng cấu là bốn phép đổi dấu của A5 (@ex:splf-v4). Trên cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$, nhóm con $\{1, \sigma\}$ giữ cố định các tọa độ của $1$ và $\sqrt 3$, nên trường cố định của nó là $\mathbb{Q}(\sqrt 3)$. Tương tự, $\{1, \tau\}$ giữ cố định $\mathbb{Q}(\sqrt 2)$ và $\{1, \sigma\tau\}$ giữ cố định $\mathbb{Q}(\sqrt 6)$. Cả nhóm giữ cố định $\mathbb{Q}$ và nhóm tầm thường giữ cố định $L$. Nhóm càng lớn thì trường càng nhỏ.

## Đại số Boole hữu hạn {#sec:eqv-link-f2 link=F2}

Mục này nối chương với F2, và phần còn lại của cuốn sách không phụ thuộc vào nó. F2 đã nghiên cứu [[boolean-algebra|đại số Boole]] qua các tiên đề của chúng. Ở đó, mọi đại số Boole hữu hạn $B$ đẳng cấu với tập lũy thừa của tập các nguyên tử của nó (F2, @thm:bool-finite-representation). @thm:eqv-boolean bổ sung các cấu xạ vào phát biểu này: các đồng cấu giữa các tập lũy thừa chính là các nghịch ảnh, nên các đại số Boole hữu hạn tạo thành một phạm trù tương đương đối ngẫu với $\mathsf{FinSet}$.

Với một đại số Boole vô hạn, các nguyên tử là không đủ, và [[stone-representation|biểu diễn Stone]] dùng các siêu lọc thay cho chúng (F2, @thm:bool-stone). Các tập hữu hạn trở thành các không gian Hausdorff compact có một cơ sở gồm các tập vừa đóng vừa mở, và nghịch ảnh của một ánh xạ liên tục lại là một đồng cấu. Đây là đối ngẫu Stone của @sec:eqv-duality, và với một đại số hữu hạn, các siêu lọc ứng với các nguyên tử.
