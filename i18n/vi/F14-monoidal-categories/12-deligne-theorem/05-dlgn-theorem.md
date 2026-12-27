---
title: "Định lý Deligne"
source: content/F14-monoidal-categories/12-deligne-theorem/05-dlgn-theorem.md
source_hash: "9bfa4b3f"
translator: agent
reviewed_by: ""
---

Chương 11 tìm ra một nhóm từ một hàm tử đến các không gian vectơ. Nếu hàm tử đi đến các siêu không gian thì ta dự đoán sẽ có một nhóm trong thế giới các siêu không gian. Nhóm như thế là gì?

Một lược đồ nhóm afin là một đại số Hopf giao hoán (@thm:tnag-hopf). Một đại số Hopf là một vị nhóm Hopf trong phạm trù các không gian vectơ, và Chương 4 định nghĩa các vị nhóm Hopf trong mỗi phạm trù đối xứng. Vậy ta thay phạm trù ấy bằng một phạm trù khác. Một *siêu đại số* là một vật vị nhóm trong phạm trù tất cả các siêu không gian với phép đối xứng của nó. Siêu đại số này là giao hoán nếu $ab = (-1)^{\lvert a \rvert \lvert b \rvert} ba$ với các phần tử thuần nhất $a$ và $b$ (@eq:brcr-super-commutative).

::: definition def:dlgn-super-group (Siêu lược đồ nhóm afin)
Cho $K$ là một trường có đặc số khác 2. Một **siêu lược đồ nhóm afin** (affine super group scheme) $G$ trên $K$ được cho bởi một vị nhóm Hopf giao hoán $\mathcal{O}(G)$ trong phạm trù đối xứng các siêu không gian trên $K$. Với một siêu đại số giao hoán $R$, các *điểm* $G(R)$ là các đồng cấu siêu đại số $\mathcal{O}(G) \to R$, với luật nhóm @eq:tnag-group-law. Một *biểu diễn* của $G$ là một siêu không gian $V$ hữu hạn chiều cùng với một đối tác động $V \to V \otimes \mathcal{O}(G)$ giữ nguyên bậc.

*Phép tự đẳng cấu chẵn lẻ* của một siêu không gian là $1$ trên phần chẵn và $-1$ trên phần lẻ. Giả sử $\varepsilon \in G(K)$ thỏa mãn $\varepsilon^2 = 1$, và giả sử phép liên hợp bởi $\varepsilon$ là phép tự đẳng cấu chẵn lẻ của $\mathcal{O}(G)$. Khi đó $\operatorname{Rep}_K(G, \varepsilon)$ là phạm trù các biểu diễn của $G$ mà trên đó $\varepsilon$ tác động như phép tự đẳng cấu chẵn lẻ.
:::

Với phép đối xứng của các siêu không gian, $\operatorname{Rep}_K(G, \varepsilon)$ là một phạm trù monoidal đối xứng có các vật đối ngẫu.

::: example ex:dlgn-super-groups (Ba loại siêu nhóm)
1. *Các nhóm thông thường.* Giả sử $\mathcal{O}(G)$ là chẵn. Phép tự đẳng cấu chẵn lẻ của nó là $1$, nên $\varepsilon$ là một phần tử thuộc tâm có cấp nhiều nhất là 2. Một biểu diễn của $G$ nhận một phân bậc từ $\varepsilon$: phần chẵn là không gian riêng của $1$, phần lẻ là không gian riêng của $-1$. Vậy $\operatorname{Rep}_K(G, \varepsilon)$ là $\operatorname{Rep}_K(G)$ với một phép đối xứng mới, trong đó có dấu $-1$ giữa hai vectơ lẻ. Với $\varepsilon = 1$, không có gì thay đổi. Với $G = \mathbb{Z}/2$ và $\varepsilon \neq 1$, ta được $\mathsf{sVect}_K$.
2. *Một căn bậc hai của số không.* Xét các siêu không gian $V$ cùng với một ánh xạ tuyến tính $D$ bậc lẻ thỏa mãn $D^2 = 0$. Cho $D$ tác động lên $V \otimes W$ bằng $D(v \otimes w) = Dv \otimes w + (-1)^{\lvert v \rvert} v \otimes Dw$. Đây là $\operatorname{Rep}_K(G, \varepsilon)$ đối với siêu nhóm có $\mathcal{O}(G) = \Lambda(\xi) \otimes \mathcal{O}(\mathbb{Z}/2)$, trong đó $\xi$ là lẻ và $\xi^2 = 0$.
3. *Các đại số ngoài.* Với $q$ ánh xạ $D_1, \dots, D_q$ thuộc loại này thỏa mãn $D_i D_j = - D_j D_i$, ta được một siêu nhóm ứng với mỗi $q$.
:::

Trong ví dụ thứ hai chỉ có hai vật đơn là $K$ và $L$. Nhưng không gian với một vectơ chẵn $v$, một vectơ lẻ $w$ và $Dv = w$ không phải là một tổng các vật đơn. Vậy phạm trù này có hữu hạn vật đơn và không nửa đơn. Đối với một nhóm hữu hạn thông thường trong đặc số 0, điều này không thể xảy ra, theo @thm:rphf-maschke.

## Phát biểu định lý

Ta nói rằng $X$ là một vật sinh tensor của một phạm trù đối xứng cứng nếu mỗi vật là một thương con của một tổng trực tiếp hữu hạn các vật $X^{\otimes m} \otimes (X^*)^{\otimes n}$, như trong @def:tnag-tensor-generator.

::: theorem thm:dlgn-deligne (Deligne)
Cho $K$ là một trường đóng đại số có đặc số 0. Cho $\mathcal{C}$ là một phạm trù abel $K$-tuyến tính với một cấu trúc monoidal đối xứng cứng sao cho:

- các lớp đẳng cấu của các vật lập thành một tập hợp, hàm tử $\otimes$ là $K$-song tuyến tính trên các cấu xạ, và $\operatorname{End}(I) = K$;
- phạm trù $\mathcal{C}$ có một [[tensor-generator|vật sinh tensor]].

Khi đó các điều sau tương đương với nhau.

1. Có một siêu lược đồ nhóm afin $G$ trên $K$ và một phần tử $\varepsilon$ như trong @def:dlgn-super-group sao cho $\mathcal{C}$ tương đương với $\operatorname{Rep}_K(G, \varepsilon)$ như các phạm trù monoidal đối xứng $K$-tuyến tính.
2. Mỗi vật của $\mathcal{C}$ có tăng trưởng vừa phải.
3. Với mỗi vật $X$ của $\mathcal{C}$ có một phân hoạch $\lambda$ sao cho $S_\lambda(X) = 0$.
:::

Định lý được phát biểu ở đây không kèm chứng minh [@deligne2002, Mệnh đề 0.5 và Định lý 0.6]. Hàm tử $\otimes$ là khớp theo @prop:rgpv-exact, và từ điều kiện 2 hoặc điều kiện 3 suy ra rằng các không gian cấu xạ có số chiều hữu hạn, nên ta không đòi hỏi hai tính chất này. Deligne viết rằng định lý vẫn đúng khi không có vật sinh tensor, nhưng chứng minh của ông dành cho trường hợp có vật sinh tensor.

Ta đã biết hai trong số các phép suy ra. Nếu có điều kiện 1 thì hàm tử quên đến các siêu không gian cho ta điều kiện 2, như ta đã thấy sau @def:dlgn-growth. Nếu có điều kiện 2 thì có điều kiện 3, theo phần 2 của @prop:dlgn-growth-schur. Phần việc thật sự là con đường từ điều kiện 3 đến điều kiện 1. Con đường này có các bước sau.

1. *Từ sự tăng trưởng đến các hàm tử Schur.* Nếu các lũy thừa tensor của $X$ tăng chậm thì có một $S_\lambda$ triệt tiêu $X$. Lớp các vật này đóng với các tổng, các tích tensor, các vật đối ngẫu, các mở rộng và các thương con [@deligne2002, Mệnh đề 0.5 và Mục 1].
2. *Một hàm tử trên một đại số lớn.* Có một siêu đại số giao hoán $R \neq 0$ và một hàm tử monoidal mạnh, đối xứng và khớp từ $\mathcal{C}$ đến các môđun trên $R$. Ảnh của mỗi $X$ là một môđun tự do với $p$ phần tử sinh chẵn và $q$ phần tử sinh lẻ [@deligne2002, Mục 2].
3. *Một hàm tử trên trường.* Có thể thay đại số $R$ bằng một đại số hữu hạn sinh. Vì $K$ đóng đại số, đại số hữu hạn sinh này có một đồng cấu đến $K$, và ta được một hàm tử đến các siêu không gian trên $K$ [@deligne2002, Mục 3 và 4].
4. *Phép dựng lại.* Hàm tử này cho ta $G$, theo cùng cách như trong @thm:tnag-deligne-milne [@deligne1990, Mục 8].

Bước 2 là nơi ta dùng việc một hàm tử Schur cho ta $0$: điều này chặn $p$ và $q$, như trong @fig:dlgn-hook-shape. Giả thiết đặc số 0 được dùng ngay từ đầu, vì các $S_\lambda$ cần các lũy đẳng $e_\lambda$.

## Phạm trù nửa đơn

Một *phạm trù hợp nhất đối xứng* trên $K$ là một phạm trù tensor trên $K$ (@def:rgpv-tensor-category) cùng với một phép đối xứng, sao cho phạm trù này nửa đơn và chỉ có hữu hạn vật đơn, sai khác một đẳng cấu.

::: corollary cor:dlgn-fusion (Phạm trù hợp nhất đối xứng)
Cho $K$ là một trường đóng đại số có đặc số 0. Mỗi phạm trù hợp nhất đối xứng trên $K$ tương đương, như một phạm trù monoidal đối xứng $K$-tuyến tính, với $\operatorname{Rep}_K(G, \varepsilon)$, trong đó $G$ là một nhóm hữu hạn và $\varepsilon$ là một phần tử thuộc tâm với $\varepsilon^2 = 1$.
:::

Ta phát biểu hệ quả này không kèm chứng minh [@deligne2002, Hệ quả 0.8], xem thêm [@etingof2015, Mục 9.9]. Có một phần dễ: một phạm trù như thế có tăng trưởng vừa phải. Gọi $X_1, \dots, X_r$ là các vật đơn, và gọi $N$ là độ dài lớn nhất của các $X \otimes X_i$. Khi đó $X^{\otimes n}$ có độ dài nhiều nhất là $N^n$, bằng quy nạp theo $n$.

Vậy trên một trường đóng đại số có đặc số 0, một phạm trù hợp nhất có phép đối xứng thì đến từ một nhóm hữu hạn với một $\varepsilon$ được chọn. Khi không có phép đối xứng, điều này còn xa mới đúng (cuốn F25). Khi không có tính nửa đơn, điều này cũng sai, theo mục thứ hai của @ex:dlgn-super-groups.

::: check chk:dlgn-theorem
1. Với nhóm tầm thường, $\operatorname{Rep}_K(G, \varepsilon)$ là phạm trù nào? Với $G = \mathbb{Z}/4$ cùng với phần tử cấp 2 của nó, những đường thẳng nào trong bốn đường thẳng là lẻ?
2. Kiểm tra $D^2 = 0$ trên $V \otimes W$ trong @ex:dlgn-super-groups. Bạn cần dấu ở đâu?
3. Phạm trù tất cả các biểu diễn của $\mathbb{Z}$ trên các không gian hữu hạn chiều thỏa mãn những điều kiện nào của @thm:dlgn-deligne?
:::
