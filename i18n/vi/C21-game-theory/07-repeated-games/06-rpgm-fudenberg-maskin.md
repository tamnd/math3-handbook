---
title: "Định lý dân gian"
source: content/C21-game-theory/07-repeated-games/06-rpgm-fudenberg-maskin.md
source_hash: "aee5f49e"
translator: agent
reviewed_by: ""
---

Sự trừng phạt nặng nhất mà những người khác có thể áp lên người chơi $i$ là lợi ích minmax $w_i$ của anh. Theo @prop:rpgm-minmax-bound, không cân bằng nào cho ít hơn. **Định lý dân gian** (folk theorem) của Fudenberg và Maskin nói rằng, với các người chơi kiên nhẫn, cận này là cận duy nhất: mọi điểm của $V^{*}$ là một lợi ích của cân bằng hoàn hảo trò chơi con. Khó khăn là việc minmax một người chơi thường tốn kém đối với những người trừng phạt. Một người trừng phạt được yêu cầu trừng phạt mãi mãi sẽ muốn dừng lại, nên lời đe dọa sẽ không đáng tin. Vì thế các chứng minh chỉ trừng phạt trong một số kỳ cố định, rồi cho những người trừng phạt một lý do để thực hiện sự trừng phạt.

## Các giả thiết

Ta giữ thiết bị công khai của @sec:rpgm-friedman. Ta cũng giả sử rằng những người trừng phạt có thể được theo dõi: mỗi bộ minmax $m^j$ của @def:rpgm-minmax có thể được chọn với một hành động *thuần* $m^j_i$ với mỗi $i \ne j$. Hành động $m^j_j$ của người chơi bị trừng phạt là một phản ứng tốt nhất thuần với $m^j_{-j}$, nên $u_j(m^j) = w_j$.

Nếu các hành động minmax phải là hỗn hợp, các chứng minh đó vẫn dùng được khi các người chơi thấy các hành động hỗn hợp mà những người trừng phạt dùng. Điều này xảy ra, chẳng hạn, khi các thiết bị ngẫu nhiên của các người chơi được thấy sau mỗi kỳ. Một cách hình thức, thêm mỗi hành động hỗn hợp $m^j_i$ thành một hành động thuần mới của người chơi $i$, với các lợi ích của mở rộng hỗn hợp. Điều này không làm đổi các lợi ích minmax và cũng không làm đổi tập khả thi, vì một hỗn hợp của các hành động hỗn hợp lại là một hành động hỗn hợp và $u(\alpha) \in V$. Fudenberg và Maskin đặt giả thiết này trong các định lý chính của họ [@fudenberg1986, p. 536], và ta trở lại nó ở cuối mục.

::: theorem thm:rpgm-fudenberg-maskin (Định lý dân gian của Fudenberg và Maskin) {lean="none: không dự định nối với Lean"}
Giả sử các giả thiết ở trên đúng.

1. Nếu $n = 2$, thì với mỗi $v \in V^{*}$ có $\underline{\delta} < 1$ sao cho với mỗi $\delta \in [\underline{\delta}, 1)$, trò chơi $G^\infty(\delta)$ có một cân bằng hoàn hảo trò chơi con với vectơ lợi ích $v$.
2. Nếu $n \ge 2$ và $V$ có các điểm trong trong $\mathbb{R}^n$, điều tương tự đúng với mỗi $v \in V^{*}$ là một điểm trong của $V$.
:::

Kế hoạch của chứng minh là như sau.

- Một sự đi lệch khỏi đường đi được theo sau bởi một sự trừng phạt dài $L$ kỳ, với một số $L$ không phụ thuộc vào $\delta$.
- $L$ được chọn đủ lớn để sự mất mát trong sự trừng phạt vượt quá mọi phần được lợi của một kỳ.
- Mỗi người trừng phạt phải thích trừng phạt hơn. Với hai người chơi, sự trừng phạt là lẫn nhau, và một sự đi lệch chỉ làm nó bắt đầu lại. Với nhiều người chơi hơn, những người trừng phạt nhận một phần thưởng nhỏ sau sự trừng phạt ($\frac12 \rho$ trong chứng minh), điều mà số chiều của $V$ làm cho khả thi.
- Mọi điều kiện đều ngặt tại $\delta = 1$, và tính liên tục theo $\delta$ hoàn tất chứng minh.

Cả hai phần dùng một thiết bị $(\Omega, \pi)$ có thể thực hiện một vài phép rút thăm cùng một lúc. Nếu cần các phép rút thăm $\lambda^0, \dots, \lambda^n$ trên các bộ thuần, cho $\omega = (\omega^0, \dots, \omega^n)$ có các tọa độ độc lập, với $\omega^l$ có luật $\lambda^l$. Một trạng thái cần phép rút thăm $\lambda^l$ đọc tọa độ $\omega^l$. Ta viết $M_i = \overline{u}_i - \underline{u}_i$.

::: proof
*Phần 1.* Cho $n = 2$ và $v \in V^{*}$. Cho $m = (m^2_1, m^1_2)$ là bộ *minmax lẫn nhau*, trong đó mỗi người chơi chơi hành động của mình chống lại người kia. Khi đó người chơi kia giữ người chơi $i$ ở mức nhiều nhất $w_i$, nên $u_i(m) \le w_i < v_i$. Chọn một số nguyên $L \ge 1$ với
$$ L \bigl( v_i - u_i(m) \bigr) > M_i \qquad (i = 1, 2) . $$
Ôtômát có trạng thái $R$ và các trạng thái $P_1, \dots, P_L$, với $q^0 = R$. Trong $R$, thiết bị chọn một bộ thuần bằng một phép rút thăm có trung bình $v$, như trong chứng minh của @thm:rpgm-friedman. Trong $P_k$, các người chơi chơi $m$. Trạng thái $P_k$ có nghĩa là "còn $k$ kỳ trừng phạt".

- Từ $R$: nếu bộ được chọn được chơi, ở lại $R$; nếu không thì đi đến $P_L$.
- Từ $P_k$: nếu $m$ được chơi, đi đến $P_{k - 1}$, trong đó $P_0$ có nghĩa là $R$; nếu không thì đi đến $P_L$.

Vậy mọi sự đi lệch làm sự trừng phạt bắt đầu lại từ đầu. Theo @eq:rpgm-state-values, $V_i(R) = v_i$ và
$$ V_i(P_k) = (1 - \delta^k) u_i(m) + \delta^k v_i = u_i(m) + \delta^k \bigl( v_i - u_i(m) \bigr) . $$
Đại lượng này giảm theo $k$, nên $V_i(P_L)$ là nhỏ nhất trong chúng.

Trong $R$, một sự đi lệch của người chơi $i$ được lợi nhiều nhất $(1 - \delta) M_i$ trong kỳ của nó, và nó làm giảm phần tiếp diễn từ $v_i$ xuống $V_i(P_L)$. Vậy phép thử của @cor:rpgm-automaton đúng nếu $\delta (v_i - V_i(P_L)) \ge (1 - \delta) M_i$. Vì $v_i - V_i(P_L) = (1 - \delta^L)(v_i - u_i(m))$, điều này là
$$ (\delta + \delta^2 + \dots + \delta^L) \bigl( v_i - u_i(m) \bigr) \ge M_i . $$ {#eq:rpgm-fm-path}
Trong $P_k$, người chơi kia chơi $m^i_j$, nên một sự đi lệch cho người chơi $i$ nhiều nhất $w_i$ trong kỳ của nó, rồi $V_i(P_L)$. Vậy phép thử đúng nếu $V_i(P_k) \ge (1 - \delta) w_i + \delta V_i(P_L)$. Vế trái nhỏ nhất với $k = L$. Với $k = L$, bất đẳng thức được viết là $(1 - \delta) u_i(m) + (1 - \delta) \delta^L (v_i - u_i(m)) \ge (1 - \delta) w_i$, tức là
$$ \delta^L \bigl( v_i - u_i(m) \bigr) \ge w_i - u_i(m) . $$ {#eq:rpgm-fm-punish}
Tại $\delta = 1$, các vế trái của @eq:rpgm-fm-path và @eq:rpgm-fm-punish là $L(v_i - u_i(m)) > M_i$ và $v_i - u_i(m) > w_i - u_i(m)$. Cả hai vế trái đều liên tục và tăng theo $\delta$. Vậy có $\underline{\delta} < 1$ sao cho cả hai bất đẳng thức đúng với $\delta \in [\underline{\delta}, 1)$ và $i = 1, 2$. Theo @cor:rpgm-automaton, khi đó bộ chiến lược là một cân bằng hoàn hảo trò chơi con với lợi ích $v$.

*Phần 2.* Cho $v \in V^{*}$ là một điểm trong của $V$. Chọn $\rho > 0$ đủ nhỏ để $v_i - \rho > w_i$ với mỗi $i$ và để hình lập phương $\{ y : \lvert y_i - v_i \rvert \le \rho \text{ với mọi } i \}$ nằm trong $V$. Với mỗi người chơi $j$, cho $x^j \in V$ là điểm với
$$ x^j_j = v_j - \rho , \qquad x^j_i = v_i - \tfrac12 \rho \quad (i \ne j) . $$
Vậy $x^j_i - x^i_i = \frac12 \rho$ với $i \ne j$: một người chơi nhận nhiều hơn sau sự trừng phạt của một người chơi khác so với sau sự trừng phạt của chính anh. Chọn một số nguyên $L \ge 1$ với $L (x^i_i - w_i) > M_i$ với mỗi $i$.

Các trạng thái là $A$, các trạng thái $B_j^k$ với $j \in N$ và $1 \le k \le L$, và các trạng thái $C_j$ với $j \in N$, với $q^0 = A$. Trong $A$, thiết bị chọn một bộ thuần bằng một phép rút thăm có trung bình $v$, và trong $C_j$ bằng một phép rút thăm có trung bình $x^j$. Trong $B_j^k$, các người chơi chơi $m^j$, và còn $k$ kỳ trừng phạt $j$. Ta nói rằng người chơi $i$ là *người đi lệch duy nhất* nếu bộ hành động khác bộ thuần được quy định ở hành động của $i$ và chỉ ở đó. Các pha được vẽ trong @fig:rpgm-phases.

- Từ $A$ và từ $C_j$: nếu người chơi $i$ là người đi lệch duy nhất, đi đến $B_i^L$; nếu không thì ở lại.
- Từ $B_j^k$: nếu một người chơi $i \ne j$ là người đi lệch duy nhất, đi đến $B_i^L$. Nếu không thì đi đến $B_j^{k - 1}$, trong đó $B_j^0$ có nghĩa là $C_j$. Hành động của chính $j$ không được kiểm tra.

Nếu nhiều người chơi đi lệch cùng một lúc, sự đi lệch bị bỏ qua. Điều này không ảnh hưởng đến phép thử, vì phép thử xét từng người đi lệch một. Theo @eq:rpgm-state-values, $V_i(A) = v_i$, $V_i(C_j) = x^j_i$ và
$$ V_i(B_j^k) = (1 - \delta^k) u_i(m^j) + \delta^k x^j_i . $$
Nói riêng $V_i(B_i^L) = (1 - \delta^L) w_i + \delta^L x^i_i$, vì $u_i(m^i) = w_i$. Có ba phép thử.

- Trong $A$ hoặc $C_j$, người chơi $i$ đi lệch. Phần tiếp diễn trên đường đi là $v_i$ hoặc $x^j_i$, và cả hai đều ít nhất bằng $x^i_i$. Sự đi lệch được lợi nhiều nhất $(1 - \delta) M_i$ và dẫn đến $V_i(B_i^L)$. Vì $x^i_i - V_i(B_i^L) = (1 - \delta^L)(x^i_i - w_i)$, phép thử đúng nếu $(\delta + \dots + \delta^L)(x^i_i - w_i) \ge M_i$.
- Trong $B_j^k$, người chơi $j$ đi lệch. Hành động của anh không làm đổi trạng thái tiếp theo, và $m^j_j$ là một phản ứng tốt nhất với $m^j_{-j}$. Vậy anh không được lợi gì.
- Trong $B_j^k$, một người trừng phạt $i \ne j$ đi lệch. Trên đường đi anh nhận $V_i(B_j^k)$. Đây là một tổ hợp lồi của $u_i(m^j)$ và $x^j_i$ với trọng số $\delta^k \ge \delta^L$ trên $x^j_i$, và cả hai số đều ít nhất bằng $\underline{u}_i$. Vậy $V_i(B_j^k) \ge (1 - \delta^L) \underline{u}_i + \delta^L x^j_i$. Một sự đi lệch cho nhiều nhất $(1 - \delta) \overline{u}_i + \delta V_i(B_i^L)$. Vậy phép thử đúng nếu
$$ (1 - \delta^L) \underline{u}_i + \delta^L x^j_i \ge (1 - \delta) \overline{u}_i + \delta \bigl[ (1 - \delta^L) w_i + \delta^L x^i_i \bigr] . $$ {#eq:rpgm-fm-reward}

Tại $\delta = 1$, điều kiện thứ nhất được viết là $L (x^i_i - w_i) > M_i$, và hai vế của @eq:rpgm-fm-reward là $x^j_i$ và $x^i_i = x^j_i - \frac12 \rho$. Mọi vế đều liên tục theo $\delta$, và vế trái của điều kiện thứ nhất tăng theo $\delta$. Vậy có $\underline{\delta} < 1$ sao cho mọi phép thử đúng với mọi $\delta \in [\underline{\delta}, 1)$, mọi $i$ và mọi $j \ne i$. Theo @cor:rpgm-automaton, bộ chiến lược là một cân bằng hoàn hảo trò chơi con với lợi ích $v$.
:::

::: figure fig:rpgm-phases {fig=c21-rpgm-phases width=0.8}
Các pha trong chứng minh phần 2 của @thm:rpgm-fudenberg-maskin. Đường đi $A$ chơi phép rút thăm cho $v$. Nếu người chơi $i$ là người đi lệch duy nhất, các người chơi minmax anh trong $L$ kỳ ở $B_i$. Sau đó họ chơi phép rút thăm cho $x^i$ ở $C_i$, phép rút thăm này cho mỗi người trừng phạt $k$ lợi ích nhiều hơn $\frac12 \rho$ so với lợi ích anh nhận ở $C_k$ sau sự trừng phạt của chính anh. Một sự đi lệch của $i$ ở $C_i$ làm $B_i$ bắt đầu lại, và một sự đi lệch của một người trừng phạt $k$ làm $B_k$ bắt đầu.
:::

Phần thưởng $\frac12 \rho$ là điều làm cho phần 2 đúng. Trong $B_j$, một người trừng phạt có thể nhận ít hơn nhiều so với lợi ích minmax của anh. Nếu anh đi lệch, đến lượt anh bị trừng phạt, và sau sự trừng phạt của mình anh nhận $x^i_i$ thay vì $x^j_i$. Với một người chơi kiên nhẫn, sự mất mát $\frac12 \rho$, kéo dài mãi mãi, lớn hơn mọi phần được lợi trong kỳ đi lệch và trong $L$ kỳ theo sau nó. Với hai người chơi không cần phần thưởng: trong bộ minmax lẫn nhau, mỗi người chơi trừng phạt người kia, và một sự đi lệch chỉ làm sự trừng phạt của chính anh bắt đầu lại.

::: example ex:rpgm-mutual-minmax (Một sự trừng phạt tốn kém)
Lấy trò chơi có các lợi ích $(2, 2)$ tại $(U, l)$, $(0, 1)$ tại $(U, r)$, $(1, 1)$ tại $(D, l)$ và $(0, 0)$ tại $(D, r)$. Hành động $l$ là trội ngặt đối với người chơi 2, và $U$ là phản ứng tốt nhất với $l$. Vậy $(U, l)$ là cân bằng Nash duy nhất, với $e = (2, 2)$. Chống lại hỗn hợp cột $q$ trên $l$, người chơi 1 nhận $2q$ hoặc $q$, nên $w_1 = 0$, đạt được bởi $r$. Chống lại hỗn hợp hàng $p$ trên $U$, người chơi 2 nhận $1 + p$ từ $l$ hoặc $p$ từ $r$, nên $w_2 = 1$, đạt được bởi $D$.

$V$ là tam giác có các đỉnh $(0, 0)$, $(0, 1)$ và $(2, 2)$. Không điểm nào của $V$ cho cả hai người chơi nhiều hơn $e$, nên @thm:rpgm-friedman không cho gì ngoài cân bằng giai đoạn. Lấy $v = (1, \frac32) = \frac12 (2, 2) + \frac12 (0, 1)$ trong $V^{*}$. Bộ minmax lẫn nhau là $m = (D, r)$, với $u(m) = (0, 0)$. Ở đây người chơi 2 trừng phạt với một cái giá: anh nhận $0$, dưới lợi ích minmax $1$ của anh. Với $M_1 = M_2 = 2$, lựa chọn $L = 3$ dùng được. Điều kiện @eq:rpgm-fm-punish cho người chơi 2 được viết là $\frac32 \delta^3 \ge 1$, tức là $\delta \ge (\frac23)^{1/3} \approx 0.874$. Điều kiện @eq:rpgm-fm-path cho người chơi 1 được viết là $\delta + \delta^2 + \delta^3 \ge 2$, điều này đúng với $\delta \ge 0.811$. Hai điều kiện còn lại yếu hơn.
:::

## Các giả thiết làm gì

Phần 2 có thể sai khi không có điều kiện về số chiều. Fudenberg và Maskin cho một trò chơi với ba người chơi trong đó mỗi người chơi nhận $1$ nếu cả ba chọn hành động thứ nhất của mình, hoặc cả ba chọn hành động thứ hai của mình, và nhận $0$ trong các trường hợp còn lại. Ở đó $w = (0, 0, 0)$, nhưng không cân bằng hoàn hảo trò chơi con nào cho ít hơn $\frac14$, với mọi $\delta < 1$ [@fudenberg1986, p. 543]. @exr:rpgm-fm-example chứng minh điều này. Trong trò chơi đó mọi người chơi luôn nhận cùng một lợi ích, nên $V$ là một đoạn thẳng, và không người trừng phạt nào có thể được thưởng mà không thưởng cả người chơi bị trừng phạt. Fudenberg và Maskin liên hệ sự thất bại này với số chiều thấp đó [@fudenberg1986, p. 543].

Fudenberg và Maskin chứng minh phần 2 cho mọi điểm của $V^{*}$, với một điểm phụ $v'$ trong phần trong của $V^{*}$ nằm dưới $v$ ở mỗi tọa độ [@fudenberg1986, p. 544]. Ta chỉ chứng minh nó cho các điểm trong của $V$, nơi một điểm như vậy dễ tìm. Vì các điểm trong của $V$ trù mật trong $V$, phiên bản của ta vẫn cho thấy mỗi điểm của $V^{*}$ là một giới hạn của các lợi ích cân bằng của các người chơi kiên nhẫn.

Có thể bỏ giả thiết rằng các hành động hỗn hợp được thấy. Fudenberg và Maskin chứng minh rằng phần 2 đúng khi các người chơi chỉ thấy các hành động (Định lý 5 của họ). Khi đó những người trừng phạt trộn như bộ minmax yêu cầu, và các phần thưởng về sau làm cho họ bàng quan giữa các hành động trong giá của hành động hỗn hợp [@fudenberg1986, pp. 552 and 553]. Họ cũng phát biểu rằng phần 1 đúng khi không có giả thiết này, và bỏ qua các chi tiết [@fudenberg1986, p. 554]. Với ba người chơi trở lên, những người khác đôi khi có thể giữ một người chơi dưới $w_i$ bằng cách cùng nhau rút các hành động của mình một cách bí mật. Fudenberg và Maskin loại trừ các sự trừng phạt tương quan như vậy [@fudenberg1986, p. 536], và ta cũng vậy (@exr:rpgm-correlated-punishers).

Các sự trừng phạt trong các chứng minh của ta chỉ phụ thuộc vào lịch sử qua pha. Fudenberg và Maskin ghi nhận rằng công trình của Abreu cho thấy, khi có chiết khấu, các sự trừng phạt đơn giản như vậy không mất gì [@fudenberg1986, p. 541]. Bài báo của Abreu xây dựng lý thuyết của các cân bằng hoàn hảo trò chơi con trong các chiến lược thuần dựa trên các bộ luật trừng phạt tối ưu và các bộ chiến lược đơn giản [@abreu1988].

::: check chk:rpgm-fudenberg-maskin
1. Trong phần 1 của chứng minh, tại sao một sự đi lệch trong lúc trừng phạt phải làm sự trừng phạt bắt đầu lại, thay vì bị bỏ qua?
2. Trong phần 2, điều gì sẽ sai nếu $x^j = x^i$ với mọi $i$ và $j$?
:::
