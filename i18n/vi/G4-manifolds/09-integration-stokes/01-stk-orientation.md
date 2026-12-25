---
title: Định hướng
source: content/G4-manifolds/09-integration-stokes/01-stk-orientation.md
source_hash: "761f2500"
translator: agent
reviewed_by: ""
---

Một đường tròn nhỏ vẽ trên một mặt có một chiều quay. Trên mặt cầu, ta có thể chọn chiều này tại mọi điểm sao cho nó thay đổi liên tục, chẳng hạn ngược chiều kim đồng hồ khi nhìn từ bên ngoài. Trên dải Möbius thì ta không làm được: mang một đường tròn nhỏ đang quay đi một vòng quanh dải, và nó quay trở lại với chiều quay ngược lại. Mục này biến hình ảnh đó thành một định nghĩa.

## Định hướng của một không gian vectơ

Trong $\mathbb{R}^2$, cơ sở $(e_1, e_2)$ quay ngược chiều kim đồng hồ, và $(e_2, e_1)$ quay cùng chiều kim đồng hồ. Ma trận biến cơ sở này thành cơ sở kia có [[determinant|định thức]] $-1$. Tổng quát, hai cơ sở có thứ tự của một không gian vectơ thực $V$ có số chiều $n \ge 1$ có cùng định hướng nếu ma trận biến cơ sở này thành cơ sở kia có định thức dương. Đây là một quan hệ tương đương với đúng hai lớp, vì định thức có tính nhân. Một **định hướng** của $V$ là một sự lựa chọn một lớp. Các cơ sở của lớp đó là các cơ sở dương, và các cơ sở còn lại là các cơ sở âm. Với $n = 0$, một định hướng là một sự lựa chọn dấu $+1$ hoặc $-1$.

Một ánh xạ tuyến tính khả nghịch $A \colon V \to W$ giữa các không gian đã định hướng bảo toàn các định hướng nếu nó biến các cơ sở dương thành các cơ sở dương. Với $V = W$, điều này đúng khi và chỉ khi $\det A > 0$. Một $n$-tensor thay phiên khác không $\alpha$ trên $V$ cũng cho một định hướng: các cơ sở có $\alpha(v_1, \dots, v_n) > 0$. Theo @eq:dfm-wedge-det, hai tensor như vậy cho cùng một định hướng khi và chỉ khi tensor này là một bội dương của tensor kia.

## Định hướng của một đa tạp

Trên một đa tạp, ta chọn một định hướng cho mỗi không gian tiếp xúc, và ta muốn sự lựa chọn đó thay đổi liên tục. Một bản đồ cho một lựa chọn như vậy trên miền của nó: cơ sở tọa độ $(\partial_1, \dots, \partial_n)$ tại mỗi điểm.

::: definition def:stk-orientation (Định hướng của đa tạp)
Cho $M$ là một đa tạp trơn có số chiều $n \ge 1$, có biên hoặc không có biên. Một định hướng theo từng điểm của $M$ chọn một định hướng của $T_pM$ cho mỗi $p \in M$. Một bản đồ $(U, x)$ là dương nếu cơ sở tọa độ của nó là dương tại mỗi điểm của $U$, và là âm nếu nó là âm tại mỗi điểm. Định hướng theo từng điểm là liên tục nếu mỗi điểm của $M$ nằm trong miền của một bản đồ dương hoặc âm. Một **định hướng của đa tạp** là một định hướng theo từng điểm liên tục. Một đa tạp là **định hướng được** nếu nó có một định hướng. Một đa tạp đã định hướng là một đa tạp cùng với một định hướng đã chọn.
:::

::: lean def:stk-orientation
:::

Một $0$-đa tạp là một tập điểm, và một định hướng của nó là một sự lựa chọn dấu tại mỗi điểm. Nếu $M$ liên thông và định hướng được, thì nó có đúng hai định hướng. Thật vậy, hai định hướng trùng nhau trên một tập mở và khác nhau trên một tập mở, theo tính liên tục, và một trong hai tập này là rỗng. Định hướng ngược của một $M$ đã định hướng được ký hiệu là $-M$.

Các bản đồ cho một mô tả thứ hai. Hai bản đồ dương $(U, x)$ và $(V, y)$ biến cơ sở dương $(\partial / \partial x^i)$ thành cơ sở dương $(\partial / \partial y^j)$ bằng ma trận Jacobi của ánh xạ chuyển $y \circ x^{-1}$. Vậy [[jacobian-determinant|định thức Jacobi]] của ánh xạ chuyển là dương trên $x(U \cap V)$.

::: definition def:stk-oriented-atlas (Tập bản đồ định hướng)
Một **tập bản đồ định hướng** của $M$ là một tập bản đồ mà mọi ánh xạ chuyển của nó đều có định thức Jacobi dương tại mỗi điểm.
:::

::: lean def:stk-oriented-atlas
:::

Nếu $n \ge 2$ hoặc $\partial M$ rỗng, các bản đồ dương của một định hướng tạo thành một tập bản đồ định hướng, theo đoạn tiếp theo. Ngược lại, một tập bản đồ định hướng xác định một định hướng: tại $p$, lấy lớp của cơ sở tọa độ của một bản đồ bất kỳ của tập bản đồ tại $p$. Các ánh xạ chuyển có định thức dương, nên lớp này không phụ thuộc vào bản đồ, và mỗi bản đồ của tập bản đồ là dương. Vậy một đa tạp có số chiều $n \ge 2$, hoặc không có biên, là định hướng được khi và chỉ khi nó có một tập bản đồ định hướng.

Một bản đồ có miền liên thông thì hoặc dương hoặc âm đối với một định hướng cho trước, vì dấu của định thức không thể thay đổi trên một tập liên thông. Một bản đồ âm trở thành dương sau khi ta đổi dấu tọa độ đầu tiên của nó, trừ khi $n = 1$ và bản đồ gặp $\partial M$, vì khi đó phép đổi dấu không giữ $\mathbb{H}^1$ lại trong chính nó. Đoạn $[a, b]$ với định hướng của $\partial_t$ cho thấy điều này: mỗi bản đồ gần $b$ có giá trị trong $\mathbb{H}^1$, chẳng hạn $b - t$, là âm. Vậy $[a, b]$ đã được định hướng nhưng không có tập bản đồ định hướng nào, và vì lý do này định nghĩa cho phép các bản đồ âm. Do đó, để định hướng một đa tạp bằng một vài bản đồ liên thông, ta chỉ cần biết dấu của các định thức chuyển.

## Mặt cầu và mặt xuyến

::: example ex:stk-sphere-atlas (Mặt cầu $S^n$)
Các bản đồ chiếu nổi $\varphi_N$ và $\varphi_S$ của @eq:smf-stereo-n phủ $S^n$, và theo @exr:smf-stereo-sn, ánh xạ chuyển của chúng là phép nghịch đảo $u \mapsto u / |u|^2$ của $\mathbb{R}^n \setminus \{0\}$. Ma trận Jacobi của nó là $|u|^{-2}(I - 2 \hat u \hat u^{T})$ với $\hat u = u / |u|$. Ma trận $I - 2 \hat u \hat u^{T}$ là phép phản xạ qua siêu phẳng vuông góc với $\hat u$, có định thức $-1$. Vậy định thức là $-|u|^{-2n}$, là số âm. Thay $\varphi_S$ bằng $\varphi_S$ hợp với phép phản xạ của tọa độ đầu tiên. Ánh xạ chuyển mới có định thức $|u|^{-2n} > 0$, và hai bản đồ tạo thành một tập bản đồ định hướng. Vậy $S^n$ định hướng được với mỗi $n \ge 1$.
:::

::: example ex:stk-torus-atlas (Mặt xuyến $T^n$)
Các bản đồ góc của $T^n = S^1 \times \dots \times S^1$ đưa mỗi điểm đến $n$ góc của nó, mỗi góc nằm trong một khoảng mở có độ dài $2\pi$. Trên phần chung của hai bản đồ như vậy, các góc sai khác nhau những bội hằng của $2\pi$ trên mỗi thành phần. Vậy mỗi ánh xạ chuyển là một phép tịnh tiến, có ma trận Jacobi $I$ và định thức $1$. Các bản đồ góc tạo thành một tập bản đồ định hướng, và $T^n$ định hướng được.
:::

Mọi tập con mở của một đa tạp định hướng được đều định hướng được, với các bản đồ thu hẹp. Một tích $M \times N$ của các đa tạp đã định hướng được định hướng bởi các bản đồ tích, có ánh xạ chuyển với định thức $\det(\cdot) \det(\cdot)$ của hai thừa số.

## Dải Möbius và các không gian xạ ảnh

Dải Möbius mở $E_1$ của @ex:vbd-mobius-band là thương của mặt phẳng theo $(t, v) \sim (t + 2\pi, -v)$. Cho $q \colon \mathbb{R}^2 \to E_1$ là ánh xạ thương, một vi phôi địa phương, và đặt $\tau(t, v) = (t + 2\pi, -v)$. Khi đó $q \circ \tau = q$, và $\det d\tau = -1$.

::: proposition prop:stk-mobius (Dải Möbius) {lean="none: thư viện này có định hướng của đa tạp, nhưng không có kết quả này"}
Dải Möbius mở $E_1$ không định hướng được.
:::

::: proof
Giả sử $E_1$ có một định hướng. Tại mỗi điểm $z$ của mặt phẳng, chọn định hướng của $T_z\mathbb{R}^2$ mà $dq_z$ biến thành định hướng của $E_1$. Đây là một định hướng theo từng điểm liên tục của mặt phẳng, vì $q$ biến các đĩa nhỏ một cách vi phôi lên các tập mở của $E_1$. Mặt phẳng liên thông, nên định hướng này là định hướng chuẩn hoặc định hướng ngược của nó tại mọi điểm. Từ $q \circ \tau = q$, ta có $dq_{\tau(z)} \circ d\tau_z = dq_z$. Vậy $d\tau_z$ biến định hướng đã chọn tại $z$ thành định hướng đã chọn tại $\tau(z)$, và $\det d\tau > 0$. Điều này mâu thuẫn với $\det d\tau = -1$.
:::

Cùng lập luận đó đúng cho mỗi thương theo một nhóm các vi phôi đảo ngược một định hướng của một phủ liên thông. Không gian xạ ảnh thực $\mathbb{R}P^n$ là thương của $S^n$ theo ánh xạ xuyên tâm đối $a(p) = -p$ (@def:smf-real-projective-space), và ánh xạ thương $\pi \colon S^n \to \mathbb{R}P^n$ là một vi phôi địa phương (@thm:smf-projective). Định hướng $S^n$ bằng pháp tuyến hướng ra ngoài: một cơ sở $(v_1, \dots, v_n)$ của $T_pS^n$ là dương nếu $(p, v_1, \dots, v_n)$ là một cơ sở dương của $\mathbb{R}^{n+1}$. Khi đó $da_p(v_i) = -v_i$ tại điểm $-p$, và $(-p, -v_1, \dots, -v_n)$ bằng $(-1)^{n+1}$ lần cơ sở $(p, v_1, \dots, v_n)$ theo nghĩa của định thức. Vậy $a$ bảo toàn định hướng của $S^n$ nếu $n$ lẻ và đảo ngược nó nếu $n$ chẵn. @fig:stk-projective minh họa trường hợp $n = 2$.

::: figure fig:stk-projective {fig=g4-stk-projective width=1.0}
Ánh xạ xuyên tâm đối của $S^2$ đảo ngược định hướng. (a) Một tam giác nhỏ $p_1 p_2 p_3$ gần cực bắc, được đi theo ngược chiều kim đồng hồ khi nhìn từ bên ngoài, và ảnh của nó $-p_1, -p_2, -p_3$ gần cực nam, được đi theo cùng chiều kim đồng hồ khi nhìn từ bên ngoài. (b) Cùng hai tam giác đó nhìn từ phía trên cực bắc và từ phía dưới cực nam, với chiều quay của chúng.
:::

::: proposition prop:stk-projective (Tính định hướng được của $\mathbb{R}P^n$) {lean="none: phát biểu dùng cấu trúc trơn của không gian xạ ảnh, mà thư viện này chưa định nghĩa"}
Với $n \ge 1$, $\mathbb{R}P^n$ định hướng được khi và chỉ khi $n$ lẻ.
:::

::: proof
Cho $n$ lẻ. Tại $[p] = \pi(p)$, cho $T_{[p]}\mathbb{R}P^n$ định hướng mà $d\pi_p$ biến định hướng của $T_pS^n$ thành. Điểm $-p$ cho cùng định hướng đó, vì $\pi \circ a = \pi$ và $a$ bảo toàn định hướng. Ảnh qua $\pi$ của các bản đồ dương của $S^n$ có miền nhỏ là các bản đồ dương của định hướng theo từng điểm này, nên nó liên tục.

Cho $n$ chẵn, và giả sử $\mathbb{R}P^n$ có một định hướng. Kéo lùi nó về $S^n$ theo $\pi$, như trong phép chứng minh của @prop:stk-mobius. Vì $S^n$ liên thông, kéo lùi này là định hướng hướng ra ngoài hoặc định hướng ngược của nó. Vì $\pi \circ a = \pi$, ánh xạ $a$ bảo toàn kéo lùi, nhưng $a$ đảo ngược định hướng của $S^n$. Đây là một mâu thuẫn.
:::

Theo @prop:smf-so3-ball, $SO(3)$ đồng phôi với $\mathbb{R}P^3$. Nó định hướng được, vì mọi nhóm Lie đều định hướng được, nhờ một khung các trường vectơ bất biến trái (@exr:stk-lie-orientable). Chương 12 trở lại với các trường này.

Các định hướng của mặt trong N2 và G3 là các trường hợp riêng. Một [[surface-orientation|định hướng của mặt]] $S$ trong $\mathbb{R}^3$ là một pháp tuyến đơn vị liên tục $N$. Nó định hướng $T_pS$ bằng các cơ sở $(v, w)$ có $\det(N, v, w) > 0$, và các bản đồ dương của G3 là các bản đồ dương của định hướng này. @prop:stk-mobius, áp dụng cho dải của N2 sau khi bỏ đi bờ của nó, cho @prop:mobius-not-orientable, vì một tập con mở của một mặt định hướng được là định hướng được.

::: check chk:stk-orientation
1. Trong các cơ sở $(e_2, e_3, e_1)$ và $(e_2, e_1, e_3)$ của $\mathbb{R}^3$, cơ sở nào có định hướng của $(e_1, e_2, e_3)$?
2. Bản đồ $(t, v) \mapsto [t, v]$ của $E_1$ trên $(0, 2\pi) \times \mathbb{R}$ và bản đồ trên $(\pi, 3\pi) \times \mathbb{R}$ chồng lên nhau trên hai dải. Tìm dấu của định thức chuyển trên mỗi dải.
3. Ánh xạ xuyên tâm đối của $S^3$ có bảo toàn định hướng hướng ra ngoài không?
:::
