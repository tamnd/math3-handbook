---
title: "Bổ đề hệ Δ tổng quát"
source: content/F9-forcing/07-chain-conditions/03-pcar-delta-system.md
source_hash: "49091f6e"
translator: agent
reviewed_by: ""
---

Làm thế nào để chỉ ra rằng một phản xích là nhỏ? Trong Chương 6, ta lấy một họ không đếm được các điều kiện hữu hạn và tìm được một họ con không đếm được có các miền xác định tạo thành một hệ Δ (@def:cnch-delta-system): hai miền xác định bất kỳ trong số đó gặp nhau trong cùng một lõi $R$. Khi đó hai điều kiện trùng nhau trên $R$ là tương thích. Bây giờ các điều kiện có lực lượng nhỏ hơn $\kappa$, với một bản số vô hạn $\kappa$ nào đó. Một họ phải lớn đến mức nào để phương pháp này vẫn dùng được?

Họ này phải lớn so với số các tập con *nhỏ* của các tập nhỏ. Với bản số $\lambda \ge 2$ và bản số vô hạn $\kappa$, đặt
$$ \lambda^{<\kappa} = \sup \{\lambda^\mu : \mu < \kappa \text{ là một bản số}\} . $$ {#eq:pcar-weak-power}
Chẳng hạn, $\lambda^{<\omega} = \lambda$ nếu $\lambda$ vô hạn, và $\lambda^{<\omega_1} = \lambda^{\aleph_0}$. Vì $2^\mu > \mu$ với mỗi $\mu < \kappa$, ta luôn có $\lambda^{<\kappa} \ge \kappa$.

::: theorem thm:pcar-delta-system (Bổ đề hệ Δ, dạng tổng quát)
Cho $\kappa$ là một bản số vô hạn, và cho $\theta > \kappa$ là một bản số chính quy sao cho $|\alpha|^{<\kappa} < \theta$ với mỗi $\alpha < \theta$. Cho $(A_i)_{i \in I}$ là một họ các tập với $|I| = \theta$ và $|A_i| < \kappa$ với mỗi $i \in I$. Khi đó có một tập $J \subseteq I$ với $|J| = \theta$ sao cho $(A_i)_{i \in J}$ là một hệ Δ.
:::

Với $\kappa = \omega$, giả thiết này nói rằng $|\alpha|^{<\omega} < \theta$, và khẳng định đó đúng với mỗi $\theta$ chính quy không đếm được. Vậy @lem:cnch-delta-system là trường hợp $\kappa = \omega$, $\theta = \omega_1$.

Ý tưởng của chứng minh là chuyển mọi thứ lên đường thẳng $\theta$. Khi đó mỗi tập $A_\delta$ có một phần nằm dưới $\delta$ và một phần từ $\delta$ trở lên, như trong @fig:pcar-delta-system. Bổ đề Fodor giữ các phần dưới ở dưới một số thứ tự cố định $\gamma$. Có ít tập con nhỏ của $\gamma$, nên nhiều phần dưới bằng nhau. Các phần trên thì ta tách rời lần lượt từng phần một. Khi đọc lần đầu, bạn có thể bỏ qua chứng minh và đọc tiếp từ @cor:pcar-fn.

::: figure fig:pcar-delta-system {fig=f9-pcar-delta-system width=0.95}
Chứng minh trên đường thẳng $\theta$. Mỗi hàng là một tập $A_\delta$ ứng với một điểm $\delta$ của tập dừng $S$. Phần của $A_\delta$ nằm dưới $\delta$ cũng nằm dưới $\gamma$, và đó là cùng một tập $R$ ở mỗi hàng. Điểm $\delta'$ tiếp theo được lấy ở trên mọi phần tử của $A_\delta$. Vậy các phần trên không có điểm chung.
:::

::: proof
Tập $I$ là hợp của các tập $I_\mu = \{i \in I : |A_i| = \mu\}$ với $\mu < \kappa$ là một bản số. Có không quá $\kappa < \theta$ tập như vậy, và $\theta$ chính quy. Vậy có một $I_\mu$ có lực lượng $\theta$. Ta bỏ các chỉ số khác, và đổi tên phần còn lại: ta có một họ $(A_\delta)_{\delta < \theta}$ gồm các tập có cùng lực lượng $\mu < \kappa$. Hợp của mọi $A_\delta$ có không quá $\theta \cdot \kappa = \theta$ phần tử (@thm:crd-union-bound). Vậy ta cũng có thể giả sử rằng $A_\delta \subseteq \theta$ với mỗi $\delta$.

*Một tập dừng.* Đặt $\nu = \mu^+$ nếu $\mu$ vô hạn, và $\nu = \omega$ nếu $\mu$ hữu hạn. Khi đó $\nu$ là một bản số chính quy với $\mu < \nu \le \kappa < \theta$. Đặt
$$ S = \{\delta < \theta : \operatorname{cf} \delta = \nu\} . $$
Tập $S$ là một tập dừng trong $\theta$. Thật vậy, cho $C$ là một tập club, và cho $c: \theta \to C$ là phép liệt kê tăng của nó. Khi đó $c(\nu) \in C$ là cận trên nhỏ nhất của dãy tăng $(c(\xi))_{\xi < \nu}$, nên độ đồng cuối của nó là $\operatorname{cf} \nu = \nu$.

*Một chặn cho các phần dưới.* Cho $\delta \in S$. Tập $A_\delta \cap \delta$ có không quá $\mu < \operatorname{cf} \delta$ phần tử. Vậy tập này không đồng cuối trong $\delta$, và nó có một chặn trên $f(\delta) < \delta$. Theo @thm:club-fodor, có một tập dừng $S' \subseteq S$ mà trên đó $f$ có giá trị không đổi. Vậy có một $\gamma < \theta$ vô hạn sao cho $A_\delta \cap \delta \subseteq \gamma$ với mọi $\delta \in S'$.

*Lõi.* Một tập con không rỗng của $\gamma$ có không quá $\mu$ phần tử là tập giá trị của một hàm từ $\mu$ vào $\gamma$. Vậy $\gamma$ có không quá $|\gamma|^\mu + 1$ tập con có lực lượng như vậy. Số này nhỏ hơn $\theta$ theo giả thiết về $\theta$. Tập dừng $S'$ có lực lượng $\theta$. Vì $\theta$ chính quy, có một tập $R \subseteq \gamma$ và một tập $S'' \subseteq S'$ có lực lượng $\theta$ với $A_\delta \cap \delta = R$ với mọi $\delta \in S''$.

*Các phần trên.* Mỗi $A_\delta$ có ít hơn $\theta$ phần tử, nên nó bị chặn trong $\theta$. Ta chọn $\delta_\xi \in S''$ bằng đệ quy theo $\xi < \theta$: cho $\delta_\xi$ là phần tử nhỏ nhất của $S''$ lớn hơn mọi $\delta_\eta$ và lớn hơn mọi phần tử của $A_{\delta_\eta}$, với mọi $\eta < \xi$. Phần tử này tồn tại, vì hợp của ít hơn $\theta$ tập con bị chặn của $\theta$ là bị chặn. Đặt $J = \{\delta_\xi : \xi < \theta\}$. Với $\eta < \xi$, ta có $A_{\delta_\eta} \subseteq \delta_\xi$. Do đó
$$ A_{\delta_\eta} \cap A_{\delta_\xi} = A_{\delta_\eta} \cap (A_{\delta_\xi} \cap \delta_\xi) = A_{\delta_\eta} \cap R = R . $$
Vậy $(A_\delta)_{\delta \in J}$ là một hệ Δ với lõi $R$.
:::

Giả thiết $|\alpha|^{<\kappa} < \theta$ chỉ được dùng ở một chỗ, khi đếm các lõi có thể có. Tính chính quy của $\theta$ được dùng ở khắp nơi. Bản số $\kappa$ có thể kỳ dị.

::: example ex:pcar-theta (Bản số θ nào đủ lớn?)
Cho các tập $A_i$ đếm được, tức là $\kappa = \omega_1$. Bổ đề cần $|\alpha|^{\aleph_0} < \theta$ với mọi $\alpha < \theta$. Với $\theta = \omega_2$, giả thiết này là $\aleph_1^{\aleph_0} < \aleph_2$, và nó đúng khi và chỉ khi CH đúng, vì $\aleph_1^{\aleph_0} = 2^{\aleph_0}$. Khi không có CH, ta có thể lấy $\theta = (2^{\aleph_0})^+$. Nói chung, $\theta = (\lambda^{<\kappa})^+$ là một lựa chọn tốt nếu $\kappa$ chính quy và $\lambda \ge 2$, như chứng minh tiếp theo cho thấy.

GCH không làm cho mỗi $\theta > \kappa$ chính quy đều đủ lớn. Đặt $\kappa = \omega_1$ và $\theta = \omega_{\omega + 1}$. Theo @thm:cof-konig, ta có $\aleph_\omega^{\aleph_0} > \aleph_\omega$. Vậy $\alpha = \omega_\omega$ là một phản ví dụ cho giả thiết này.
:::

## Các hàm bộ phận có lực lượng nhỏ hơn κ

::: corollary cor:pcar-fn (Điều kiện xích của Fn(I, J, κ))
Cho $\kappa$ là một bản số vô hạn, và cho $I$ và $J$ là các tập với $|J| \ge 2$. Khi đó $\operatorname{Fn}(I, J, \kappa)$ có $(|J|^{<\kappa})^+$-cc.
:::

::: proof
Đặt $\lambda = |J|^{<\kappa}$ và $\theta = \lambda^+$. Khi đó $\theta$ chính quy, và $\theta > \lambda \ge \kappa$.

*Cho $\kappa$ chính quy.* Trước hết ta chỉ ra rằng $\lambda^{<\kappa} = \lambda$. Tập $H$ gồm mọi hàm từ một số thứ tự nhỏ hơn $\kappa$ vào $J$ có lực lượng $\kappa \cdot \lambda = \lambda$. Cho $\mu < \kappa$ là một bản số, và cho $h: \mu \to H$. Vì $\kappa$ chính quy, độ dài của các hàm $h(\xi)$ có một chặn $\beta < \kappa$. Với $\beta$ cố định, một hàm $h$ như vậy được cho bởi $\mu$ hàm từ các phần của $\beta$ vào $J$. Vậy có không quá $(|J| + 1)^{|\beta| \cdot \mu} \le \lambda$ hàm như vậy (với $|J|$ hữu hạn, chú ý rằng $(|J| + 1)^\rho = 2^\rho$ với mỗi $\rho$ vô hạn). Có $\kappa$ cách chọn $\beta$. Vậy $\lambda^\mu = |H|^\mu \le \kappa \cdot \lambda = \lambda$.

Mỗi $\alpha < \theta$ có $|\alpha| \le \lambda$, nên $|\alpha|^{<\kappa} \le \lambda < \theta$. Ta có thể dùng @thm:pcar-delta-system. Cho $(p_i)_{i < \theta}$ là một họ các điều kiện. Có một tập $K \subseteq \theta$ có lực lượng $\theta$ sao cho các miền xác định $\operatorname{dom}(p_i)$ với $i \in K$ tạo thành một hệ Δ với một lõi $R$. Ở đây $|R| < \kappa$. Có không quá $|J|^{|R|} \le \lambda < \theta$ hàm từ $R$ vào $J$. Vậy có $i \ne j$ trong $K$ với $p_i \restriction R = p_j \restriction R$. Khi đó $p_i \cup p_j$ là một hàm có ít hơn $\kappa$ phần tử. Hàm này là một mở rộng chung của $p_i$ và $p_j$. Vậy không có phản xích nào có lực lượng $\theta$.

*Cho $\kappa$ kỳ dị.* Cho $(p_i)_{i < \theta}$ là một họ các điều kiện. Vì $\theta > \kappa$ chính quy, có một bản số vô hạn $\mu < \kappa$ sao cho $|p_i| \le \mu$ với $\theta$ chỉ số $i$. Các $p_i$ này là các điều kiện của $\operatorname{Fn}(I, J, \mu^+)$, và $\mu^+ < \kappa$ là chính quy. Theo trường hợp thứ nhất, poset này có $(|J|^\mu)^+$-cc, và $(|J|^\mu)^+ \le \theta$. Vậy có hai trong số các $p_i$ tương thích.
:::

Ba trường hợp sau được dùng thường xuyên.

- Poset $\operatorname{Fn}(I, J)$ với $2 \le |J| \le \aleph_0$: ở đây $|J|^{<\omega} = \aleph_0$, và ta lại được ccc.
- Poset $\operatorname{Fn}(I, 2, \omega_1)$: ở đây $2^{<\omega_1} = 2^{\aleph_0}$, nên poset có $(2^{\aleph_0})^+$-cc. Khi CH đúng, đây là $\omega_2$-cc. Tập $I$ có thể có lực lượng tùy ý.
- Poset $\operatorname{Fn}(I, J, \kappa)$ với $|J| = \lambda \ge \kappa$: poset này có $(\lambda^{<\kappa})^+$-cc.

Chặn này gần với chặn tốt nhất có thể có. Cho $|I| \ge \kappa$. Với mỗi $\mu < \kappa$, các hàm có một miền xác định cố định có lực lượng $\mu$ tạo thành một phản xích có lực lượng $|J|^\mu$.

::: check chk:pcar-delta-system
1. Lõi của một hệ Δ gồm các tập đôi một rời nhau là gì? Chứng minh làm gì nếu mọi tập $A_\delta$ bằng nhau?
2. Vì sao chứng minh dùng các điểm $\delta$ có độ đồng cuối $\mu^+$, mà không dùng các điểm có độ đồng cuối $\omega$?
3. Giả sử GCH đúng. Với những $\theta$ nào thì @cor:pcar-fn cho $\theta$-cc của $\operatorname{Fn}(\omega_7, 2, \omega_3)$?
4. Họ $(A_\alpha)_{\alpha < \omega_1}$ với $A_\alpha = \alpha$ gồm các tập đếm được. Họ này có một họ con không đếm được là một hệ Δ hay không?
:::
