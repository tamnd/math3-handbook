---
title: Compact hóa Stone-Čech
source: content/F6-category-theory/07-adjoint-functor-theorems/05-aft-stone-cech.md
source_hash: "8d1c8988"
translator: agent
reviewed_by: ""
---

Chương 6 đã dựng compact hóa Stone-Čech $\beta X$ như bao đóng của $X$ trong một khối lập phương $[0, 1]^J$ (@prop:adj-stone-cech). Mục này chứng minh sự tồn tại của nó bằng @thm:aft-general, không cần khối lập phương. Đầu vào là định lý Tychonoff và một cận về cỡ của một không gian Hausdorff có một tập con trù mật với cỡ cho trước.

## Các không gian Hausdorff compact lập thành một phạm trù đầy đủ

Cho $\mathsf{CHaus}$ là phạm trù con đầy của $\mathsf{Top}$ gồm các [[hausdorff-space|không gian Hausdorff]] compact, với phép bao hàm $I \colon \mathsf{CHaus} \to \mathsf{Top}$.

::: proposition prop:aft-compact-complete (Giới hạn của các không gian Hausdorff compact)
Phạm trù $\mathsf{CHaus}$ đầy đủ, và $I$ bảo toàn giới hạn.
:::

::: proof
Cho $(K_i)_{i \in J}$ là một họ các không gian Hausdorff compact. Không gian tích $\prod_i K_i$ compact theo định lý Tychonoff (@thm:tych-tychonoff). Nó là Hausdorff. Hai điểm $y \ne z$ khác nhau tại một $i$ nào đó. Nếu $U$ và $V$ là các lân cận mở rời nhau của $y_i$ và $z_i$ trong $K_i$ thì $\pi_i^{-1}(U)$ và $\pi_i^{-1}(V)$ là các lân cận mở rời nhau của $y$ và $z$. Nó là một tích trong $\mathsf{Top}$ (@thm:lim-top), và do đó là một tích trong phạm trù con đầy $\mathsf{CHaus}$.

Cho $f, g \colon K \to L$ là các ánh xạ liên tục giữa các không gian Hausdorff compact. Bộ cân bằng của chúng trong $\mathsf{Top}$ là $E = \{ x \in K : f(x) = g(x) \}$, với tôpô con. Nó là nghịch ảnh của đường chéo $\{ (y, y) : y \in L \}$ qua ánh xạ liên tục $x \mapsto (f(x), g(x))$ vào $L \times L$. Đường chéo đóng vì $L$ là Hausdorff, nên $E$ đóng trong $K$. Khi đó $E$ compact theo @thm:tcpt-closed-subset, và Hausdorff vì là một không gian con của $K$. Vậy $E$ là một bộ cân bằng trong $\mathsf{CHaus}$.

Theo @thm:lim-products-equalizers, $\mathsf{CHaus}$ đầy đủ, với mỗi giới hạn được dựng từ các tích và các bộ cân bằng giống như trong $\mathsf{Top}$. Vậy $I$ bảo toàn giới hạn.
:::

::: lean prop:aft-compact-complete
:::

Điều kiện Hausdorff được dùng hai lần: cho đường chéo đóng, và sau đó cho cận về cỡ. Các không gian compact không Hausdorff có cùng các tích, theo định lý Tychonoff, nhưng một bộ cân bằng của hai ánh xạ vào một không gian không Hausdorff không nhất thiết đóng.

## Một cận về cỡ

@fig:aft-stone-cech cho thấy hai sự kiện tạo ra tập nghiệm. Một ánh xạ vào một không gian Hausdorff compact phân tích qua bao đóng của ảnh của nó. Một không gian Hausdorff có một tập trù mật $D$ không lớn hơn $D$ quá nhiều.

::: figure fig:aft-stone-cech {fig=f6-aft-stone-cech width=0.95}
Một không gian có ảnh trù mật trong một không gian Hausdorff compact, và cận về cỡ của nó. Bên trái: một ánh xạ liên tục $f \colon X \to K$ vào một không gian Hausdorff compact phân tích qua bao đóng $K'$ của $f(X)$, một không gian compact và Hausdorff, trong đó $f(X)$ trù mật. Bên phải: vì sao $K'$ không quá lớn. Hai điểm $y$ và $z$ của một không gian Hausdorff có một tập trù mật $D$ có các lân cận mở rời nhau $U$ và $V$, và các vết $U \cap D$ và $V \cap D$ phân biệt chúng. Vậy $y \mapsto \{U \cap D : U \text{ là một tập mở chứa } y\}$ là đơn ánh, và không gian có nhiều nhất $2^{2^{|D|}}$ điểm. Chương trình xét mỗi tôpô trên nhiều nhất $4$ điểm và mỗi tập trù mật $D$. Nó kiểm tra rằng ánh xạ là đơn ánh khi không gian là Hausdorff, và nó tìm ra không gian Sierpiński và không gian thô có $2$ điểm trong số các không gian mà ánh xạ không đơn ánh.
:::

::: lemma lem:aft-dense-bound (Cỡ của một không gian Hausdorff)
Cho $Y$ là một không gian Hausdorff có một [[dense-subset|tập con trù mật]] $D$. Khi đó $|Y| \le 2^{2^{|D|}}$.
:::

::: proof
Với $y \in Y$, đặt $\tau(y) = \{ U \cap D : U \text{ mở}, \ y \in U \}$, một tập các tập con của $D$. Vậy $\tau$ là một ánh xạ $Y \to \mathcal{P}(\mathcal{P}(D))$, và chỉ cần chứng minh rằng $\tau$ là đơn ánh.

Cho $y \ne z$, và cho $U \ni y$ và $V \ni z$ là các tập mở rời nhau. Khi đó $U \cap D \in \tau(y)$. Giả sử $U \cap D \in \tau(z)$, tức là $U \cap D = W \cap D$ với một tập mở $W \ni z$. Tập mở $W \cap V$ chứa $z$, nên nó gặp tập trù mật $D$ tại một điểm $d$ nào đó. Khi đó $d \in W \cap D = U \cap D$, nên $d \in U \cap V$, một tập rỗng. Vậy $U \cap D \notin \tau(z)$, và $\tau(y) \ne \tau(z)$.
:::

::: lean lem:aft-dense-bound
:::

Điều kiện Hausdorff là cần thiết. Một không gian thô $Y$ có cỡ bất kỳ có tập con trù mật $\{y\}$ với mỗi $y \in Y$, và $\tau$ là hằng. Chương trình đằng sau @fig:aft-stone-cech tìm ra những phản ví dụ nhỏ nhất như vậy: không gian thô có $2$ điểm, và không gian Sierpiński $\{0, 1\}$ với các tập mở $\varnothing$, $\{1\}$, $\{0, 1\}$ và $D = \{1\}$.

## Compact hóa

::: proposition prop:aft-stone-cech (Compact hóa Stone-Čech theo định lý tổng quát)
Phép bao hàm $I \colon \mathsf{CHaus} \to \mathsf{Top}$ có một liên hợp trái $\beta$.
:::

::: proof
Theo @prop:aft-compact-complete, $\mathsf{CHaus}$ đầy đủ và $I$ bảo toàn giới hạn. Cho $X$ là một không gian, đặt $\kappa = 2^{2^{|X|}}$, và cho $M$ là một tập với $|M| = \kappa$. Cho $\Sigma$ là tập các cặp $(K, f)$ gồm một không gian Hausdorff compact $K$ có tập nền là một tập con của $M$ và một ánh xạ liên tục $f \colon X \to K$. Một tôpô trên $A \subseteq M$ là một tập con của $\mathcal{P}(A)$, nên $\Sigma$ là một tập.

Cho $g \colon X \to L$ là một ánh xạ liên tục vào một không gian Hausdorff compact. Cho $L'$ là bao đóng của $g(X)$ trong $L$. Nó compact theo @thm:tcpt-closed-subset và Hausdorff vì là một không gian con, và $g(X)$ trù mật trong $L'$. Theo @lem:aft-dense-bound, $|L'| \le 2^{2^{|g(X)|}} \le \kappa$. Chuyển tôpô của $L'$ sang một tập con của $M$ bằng một song ánh $\beta'$, gọi $K$ là kết quả và đặt $f = \beta' \circ g$. Khi đó $(K, f) \in \Sigma$, và $g$ bằng $f$ theo sau bởi phép đồng phôi $K \to L'$ và phép bao hàm $L' \to L$. Vậy $\Sigma$ là một tập nghiệm tại $X$, và @thm:aft-general cho một liên hợp trái.
:::

::: lean prop:aft-stone-cech
:::

Theo @thm:adj-unique, $\beta X$ này là không gian của @prop:adj-stone-cech, sai khác một phép đồng phôi duy nhất tương thích với các ánh xạ từ $X$. Hai chứng minh dùng những công cụ khác nhau. Chứng minh của Chương 6 cần đoạn $[0, 1]$ và các ánh xạ vào nó, và nó cho một mô hình cụ thể. Chứng minh ở đây chỉ cần định lý Tychonoff và @lem:aft-dense-bound, và đoạn đơn vị không xuất hiện. @sec:aft-special cho một chứng minh thứ ba, bằng định lý hàm tử liên hợp đặc biệt, trong đó đoạn đơn vị trở lại như một vật đối tách.

Ba trường hợp cho thấy đơn vị $\eta_X \colon X \to \beta X$ làm gì.

1. Nếu $X$ là Hausdorff compact thì cấu xạ đồng nhất của $X$ là một mũi tên phổ dụng từ $X$ tới $I$, vì $I$ đầy. Vậy $\eta_X$ là một phép đồng phôi, theo @thm:adj-unique.
2. Nếu $X$ [[completely-regular-space|chính quy hoàn toàn]], chẳng hạn một không gian mêtric, thì $\eta_X$ là một phép nhúng lên một không gian con trù mật. Đây là compact hóa của G1, Chương 9.
3. Nếu $X$ là một không gian thô có hai điểm thì mỗi ánh xạ liên tục từ $X$ tới một không gian Hausdorff là hằng. Vậy $\beta X$ là một điểm duy nhất.

::: check chk:aft-stone-cech
1. Cho một không gian compact không Hausdorff, và hai ánh xạ liên tục vào nó có bộ cân bằng không đóng.
2. Cho $X = \mathbb{N}$ với tôpô rời rạc. @lem:aft-dense-bound cho cận nào đối với $|\beta \mathbb{N}|$?
3. Cho $X$ là không gian Sierpiński. Hãy mô tả $\beta X$.
:::
