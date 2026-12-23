---
title: "Nguyên lý d'Alembert"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/02-lagm-dalembert.md
source_hash: "ff155364"
translator: agent
reviewed_by: ""
---

Một thanh kéo quả nặng bằng một lực mà không công thức nào cho trước: lực phụ thuộc vào chuyển động. Ta cần một định luật cho nó. Định luật nói một lực như vậy có thể hướng theo phương nào [@arnold1989, §21].

## Lực và dịch chuyển

Ta viết $\mathbf{x} \in \mathbb{R}^d$ cho tất cả các vị trí cùng lúc, và $m$ cho ma trận đường chéo có khối lượng của mỗi điểm ở các chỗ của điểm đó. Dấu chấm là tích vô hướng của $\mathbb{R}^d$. Khi đó $m\mathbf{x}''$ có các phần tử $m_i \mathbf{x}_i''$, và động năng là $T = \frac12 \mathbf{x}' \cdot m\mathbf{x}'$. Các lực đã biết, như trọng lực, lập thành vectơ $\mathbf{F}(\mathbf{x}, \mathbf{x}', t)$.

::: definition def:lagm-virtual-displacement (Dịch chuyển ảo)
Cho $Q \subseteq \mathbb{R}^d$ là không gian cấu hình của một hệ. Một **dịch chuyển ảo** tại vị trí $\mathbf{x} \in Q$ là một [[tangent-vector-manifold|vectơ tiếp xúc]] $\mathbf{w} \in T_{\mathbf{x}}Q$.
:::

::: lean def:lagm-virtual-displacement
:::

Một dịch chuyển ảo là vận tốc của một đường cong trong $Q$ đi qua $\mathbf{x}$ (@prop:sie-tangent-subspace). Nó không nhất thiết là vận tốc của chuyển động. Nó nói hệ có thể chuyển động như thế nào nếu nó chuyển động lúc này, và các sách cũ viết $\delta\mathbf{x}$ cho nó.

::: definition def:lagm-ideal-constraint (Ràng buộc lý tưởng)
Cho $\mathbf{x}(t)$ là một đường cong trơn trong $Q$. Lực gọi là **lực ràng buộc** dọc theo nó là
$$ \mathbf{R}(t) = m\mathbf{x}''(t) - \mathbf{F}(\mathbf{x}(t), \mathbf{x}'(t), t) . $$ {#eq:lagm-constraint-force}
Ràng buộc là một ràng buộc lý tưởng dọc theo đường cong khi $\mathbf{R}(t)$ không sinh công trên các dịch chuyển ảo: $\mathbf{R}(t) \cdot \mathbf{w} = 0$ với mọi $t$ và mọi $\mathbf{w} \in T_{\mathbf{x}(t)}Q$. Khi đó đường cong là một chuyển động của hệ với ràng buộc lý tưởng.
:::

::: lean def:lagm-ideal-constraint
:::

Lực $\mathbf{R}$ là cái phải cộng thêm vào $\mathbf{F}$ để các phương trình Newton $m\mathbf{x}'' = \mathbf{F} + \mathbf{R}$ đúng. Một thanh với các khớp quay tự do và một đường ray trơn nhẵn là lý tưởng. Một đường ray có ma sát thì không, vì ma sát hướng ngược với vận tốc, vốn tiếp xúc với $Q$. Cũng có thể tạo ra một ràng buộc bằng các lò xo mạnh giữ hệ ở gần $Q$. Trong giới hạn các lò xo mạnh vô hạn, một chuyển động xuất phát trên $Q$ với một vận tốc tiếp xúc với $Q$ tuân theo một ràng buộc lý tưởng [@arnold1989, §17].

## Nguyên lý

::: theorem thm:lagm-dalembert (Nguyên lý d'Alembert)
Cho $\mathbf{x}(t)$ là một đường cong trơn trong không gian cấu hình $Q \subseteq \mathbb{R}^d$. Các điều sau tương đương.

1. Đường cong là một chuyển động của hệ với ràng buộc lý tưởng.
2. Tại mọi thời điểm $t$ vectơ $m\mathbf{x}'' - \mathbf{F}$ vuông góc với $Q$ tại $\mathbf{x}(t)$:
$$ (m\mathbf{x}'' - \mathbf{F}) \cdot \mathbf{w} = 0 \qquad \text{với mọi dịch chuyển ảo } \mathbf{w} \in T_{\mathbf{x}(t)}Q . $$ {#eq:lagm-dalembert}
3. Tại mọi thời điểm $t$, trong một bản đồ tại $\mathbf{x}(t)$ với nghịch đảo $\mathbf{X}$, có $n$ phương trình $(m\mathbf{x}'' - \mathbf{F}) \cdot \partial\mathbf{X}/\partial q^i = 0$ đúng, $i = 1, \dots, n$.
:::

::: proof
Cho đường cong thỏa mãn 1. Theo @eq:lagm-constraint-force, $m\mathbf{x}'' - \mathbf{F} = \mathbf{R}$, và $\mathbf{R} \cdot \mathbf{w} = 0$ với mỗi $\mathbf{w} \in T_{\mathbf{x}(t)}Q$ theo @def:lagm-ideal-constraint. Đây là 2. Ngược lại, cho 2 đúng, và đặt $\mathbf{R} = m\mathbf{x}'' - \mathbf{F}$. Khi đó các phương trình Newton đúng với lực $\mathbf{F} + \mathbf{R}$, và $\mathbf{R}$ không sinh công trên các dịch chuyển ảo. Đây là 1.

Các vectơ $\partial\mathbf{X}/\partial q^i$ nằm trong $T_{\mathbf{x}(t)}Q$, nên 2 cho 3. Chúng lập thành một cơ sở theo @def:lagm-generalized-coordinates, và vế trái của @eq:lagm-dalembert tuyến tính theo $\mathbf{w}$. Vậy 3 cho 2.
:::

::: lean thm:lagm-dalembert
:::

Phần 2 của định lý là **nguyên lý d'Alembert**. Nó không có lực nào chưa biết. Trong hình vẽ @fig:lagm-dalembert, $\mathbf{F}$ và $m\mathbf{x}''$ không nhất thiết tiếp xúc với $Q$ hay vuông góc với nó, nhưng hiệu của chúng thì vuông góc. Với $m\mathbf{x}'' = \mathbf{0}$ nguyên lý mô tả sự cân bằng: các lực đã biết không sinh công trên một dịch chuyển ảo nào.

::: figure fig:lagm-dalembert {fig=c8-lagm-dalembert width=0.8}
Nguyên lý d'Alembert cho một điểm trên một mặt cầu. Dịch chuyển ảo $\mathbf{w}$ nằm trong mặt phẳng tiếp xúc tại $\mathbf{x}$. Lực $\mathbf{F}$ hướng xuống dưới, và $m\mathbf{x}''$ hướng vào trong mặt cầu. Hiệu $m\mathbf{x}'' - \mathbf{F}$ vuông góc với mặt phẳng đó.
:::

## Độ lớn của lực

Nguyên lý loại lực ràng buộc khỏi các phương trình. Khi ta muốn biết nó, chẳng hạn để chọn một sợi dây không bị đứt, các gradient của ràng buộc trả nó lại.

::: proposition prop:lagm-constraint-force (Lực ràng buộc bằng các nhân tử)
Cho $Q = \mathbf{g}^{-1}(\mathbf{c})$ như trong @def:lagm-configuration-space, và cho $\mathbf{x}(t)$ là một chuyển động với ràng buộc lý tưởng. Tại mỗi thời điểm có duy nhất các số $\lambda_1, \dots, \lambda_k$ với
$$ m\mathbf{x}'' - \mathbf{F} = \mathbf{R} = \lambda_1 \nabla g_1(\mathbf{x}) + \dots + \lambda_k \nabla g_k(\mathbf{x}) . $$ {#eq:lagm-multipliers}
Chúng là nghiệm của hệ tuyến tính, với $i = 1, \dots, k$,
$$ \sum_{j=1}^k \bigl( \nabla g_i \cdot m^{-1} \nabla g_j \bigr) \lambda_j = -\mathbf{x}' \cdot D^2 g_i(\mathbf{x}) \, \mathbf{x}' - \nabla g_i \cdot m^{-1}\mathbf{F} , $$ {#eq:lagm-multiplier-system}
trong đó $D^2 g_i$ là ma trận các đạo hàm riêng cấp hai. Ma trận của hệ này xác định dương.
:::

::: proof
Cố định $t$ và cho $\mathbf{a} = \mathbf{x}(t)$ và $\mathbf{R} = \mathbf{R}(t)$. Trong một bản đồ tại $\mathbf{a} = \mathbf{X}(q_0)$, công thức Taylor cho $\mathbf{X}(q) - \mathbf{a} = \mathbf{w} + O(\lvert q - q_0\rvert^2)$ với $\mathbf{w} \in T_{\mathbf{a}}Q$. Vì $\mathbf{R} \cdot \mathbf{w} = 0$ và $\mathbf{X}$ là một phép dìm, có một hằng số $K$ với $\lvert \mathbf{R} \cdot (\mathbf{y} - \mathbf{a}) \rvert \le K\lvert \mathbf{y} - \mathbf{a}\rvert^2$ cho $\mathbf{y} \in Q$ gần $\mathbf{a}$. Vậy hàm
$$ f(\mathbf{y}) = \mathbf{R} \cdot (\mathbf{y} - \mathbf{a}) - (K + 1)\lvert \mathbf{y} - \mathbf{a}\rvert^2 $$
có một cực đại địa phương trên $Q$ tại $\mathbf{a}$, và $\nabla f(\mathbf{a}) = \mathbf{R}$. Theo @thm:lagrange-several-constraints, $\mathbf{R} = \sum_j \lambda_j \nabla g_j(\mathbf{a})$ với các $\lambda_j$ duy nhất.

Lấy đạo hàm $g_i(\mathbf{x}(t)) = c_i$ hai lần: $\nabla g_i \cdot \mathbf{x}'' + \mathbf{x}' \cdot D^2 g_i \, \mathbf{x}' = 0$. Thay $\mathbf{x}'' = m^{-1}(\mathbf{F} + \sum_j \lambda_j \nabla g_j)$. Đây là @eq:lagm-multiplier-system. Với các số $z_i$, không đồng thời bằng $0$, cho $\mathbf{n} = \sum_i z_i \nabla g_i \ne \mathbf{0}$. Khi đó $\sum_{i,j} z_i z_j \nabla g_i \cdot m^{-1}\nabla g_j = \mathbf{n} \cdot m^{-1}\mathbf{n} > 0$, nên ma trận xác định dương.
:::

::: lean prop:lagm-constraint-force
:::

::: example ex:lagm-tension (Lực căng của một con lắc)
Một quả nặng có khối lượng $m$ treo trên một thanh có độ dài $\ell$, trong mặt phẳng hoặc trong không gian, với lực $\mathbf{F} = -mg\mathbf{e}$, trong đó $\mathbf{e}$ hướng lên trên. Lấy $g_1(\mathbf{x}) = \lvert\mathbf{x}\rvert^2$, nên $\nabla g_1 = 2\mathbf{x}$ và $D^2 g_1 = 2I$. Hệ @eq:lagm-multiplier-system là một phương trình duy nhất $(4\ell^2/m)\lambda = -2\lvert\mathbf{x}'\rvert^2 + 2g\,\mathbf{x} \cdot \mathbf{e}$. Với $\mathbf{x} \cdot \mathbf{e} = -\ell\cos\theta$,
$$ \mathbf{R} = 2\lambda\mathbf{x} = -m\Bigl( \frac{\lvert\mathbf{x}'\rvert^2}{\ell} + g\cos\theta \Bigr) \frac{\mathbf{x}}{\ell} . $$ {#eq:lagm-tension}
Khi nằm yên ở điểm thấp nhất, thanh kéo lên với lực $mg$. Một quả nặng xuất phát từ trạng thái nghỉ với thanh nằm ngang có $\lvert\mathbf{x}'\rvert^2 = 2g\ell$ ở điểm thấp nhất, theo năng lượng, và ở đó thanh kéo với lực $3mg$. @fig:lagm-constraint cho thấy $\mathbf{R}$ dọc theo một chuyển động của con lắc cầu.
:::

::: figure fig:lagm-constraint {fig=c8-lagm-constraint width=0.75}
Lực ràng buộc $\mathbf{R}$ tại năm điểm của một chuyển động của con lắc cầu. Các mũi tên nằm dọc theo thanh, vuông góc với mặt cầu, và chúng dài nhất tại các điểm thấp, nơi quả nặng chuyển động nhanh. Dọc theo chuyển động được tính, $\mathbf{R}$ vuông góc với vận tốc với sai số $10^{-10}$.
:::

::: pitfall pit:lagm-moving-constraint (Một ràng buộc chuyển động có thể sinh công)
Cho ràng buộc thay đổi theo thời gian, như với một hạt cườm trên một vòng do một động cơ quay. Tại mỗi thời điểm $t$ các vị trí lập thành một đa tạp $Q_t$, và các dịch chuyển ảo là các vectơ tiếp xúc của $Q_t$ tại thời điểm cố định đó. Vận tốc của hạt cườm còn có một phần dọc theo chuyển động của vòng. Vậy vận tốc không nhất thiết là một dịch chuyển ảo, và lực ràng buộc có thể sinh công trên hạt cườm.
:::

::: check chk:lagm-dalembert
1. Một khối trượt xuống một mặt phẳng trơn nhẵn tạo với phương ngang góc $\alpha$. Tìm độ lớn của lực ràng buộc.
2. Một điểm có khối lượng $m$ chuyển động trên một đường tròn có bán kính $\ell$ với tốc độ $v$, và không lực đã biết nào tác động. Tìm $\lambda$ với $g_1 = \lvert\mathbf{x}\rvert^2$, và $\mathbf{R}$.
3. Với khối của câu hỏi 1, cho một dịch chuyển ảo không phải là một bội của vận tốc.
:::
