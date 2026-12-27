---
title: "Liên kết: các xích Markov dùng để lấy mẫu"
source: content/D14-computational-complexity/07-counting-complexity/10-shrp-link-chains.md
source_hash: "48732fd9"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của P4 Quá trình ngẫu nhiên. Các chương sau không phụ thuộc vào mục này.

## Một xích trên các cặp ghép {#sec:shrp-link-matchings link=P4}

Cho $\Gamma$ là một đồ thị có $r \geq 1$ cạnh. Ta muốn lấy ngẫu nhiên một trong tất cả các cặp ghép của đồ thị, kể cả cặp ghép rỗng và những cặp ghép không hoàn hảo. Một xích Markov đi trên tập tất cả các cặp ghép. Trong một bước từ cặp ghép $M$, xích đứng yên với xác suất $\frac12$. Trong trường hợp còn lại, xích chọn một cạnh $uv$ theo phân phối đều.

1. Nếu $uv \in M$, xích bỏ $uv$.
2. Nếu cả $u$ và $v$ đều tự do, xích thêm $uv$.
3. Nếu đúng một trong hai đỉnh $u$ và $v$ được phủ, xích đặt $uv$ vào chỗ của cạnh phủ đỉnh đó.
4. Trong mọi trường hợp khác, xích đứng yên.

Mỗi bước di chuyển có thể đi ngược lại với cùng xác suất $\frac{1}{2r}$. Vậy ma trận chuyển là đối xứng, và phân phối đều là phân phối dừng. Từ mọi cặp ghép đều đến được cặp ghép rỗng, nên xích là tối giản. Xích này lười (@def:mixt-lazy), và hội tụ về phân phối đều.

::: proposition prop:shrp-matchings-samples (Từ các mẫu đến một số đếm) {lean="none: một cận cho tích của các trung bình độc lập, cho một thuật toán lấy ngẫu nhiên các cặp ghép"}
Gọi $e_1, \dots, e_r$ là các cạnh, và gọi $N_i$ là số cặp ghép chỉ dùng các cạnh $e_1, \dots, e_i$. Cho $e \geq 1$. Với mỗi $i$, lấy $t = 18 r e^2$ cặp ghép độc lập có phân phối đều trong số $N_i$ cặp ghép này, và gọi $Y_i$ là tỉ lệ các cặp ghép không chứa $e_i$ trong số $t$ cặp ghép đã lấy. Khi đó $1 / (Y_1 \cdots Y_r)$ sai khác $N_r$ không quá $\frac1e N_r$ với xác suất ít nhất là $\frac34$.
:::

::: proof
Kỳ vọng của $Y_i$ là $\rho_i = N_{i-1} / N_i$, và $N_0 = 1$, nên tích của các kỳ vọng là $1 / N_r$. Nếu bỏ $e_i$ khỏi các cặp ghép chứa nó, ta được các cặp ghép khác nhau không chứa $e_i$. Vậy $N_i \leq 2 N_{i-1}$ và $\rho_i \geq \frac12$. Khi đó $\mathbb{E}[Y_i^2] = \rho_i^2 + \frac{\rho_i (1 - \rho_i)}{t} \leq \rho_i^2 (1 + \frac1t)$. Với tích $Y$ của các biến độc lập $Y_i$ và với $\delta = \frac{1}{18 e^2}$, ta được
$$ \frac{\operatorname{Var}(Y)}{\mathbb{E}[Y]^2} \leq \left( 1 + \tfrac1t \right)^r - 1 \leq \exp(\delta) - 1 \leq \delta + \delta^2 \leq \frac{1}{16 e^2} . $$
Theo @thm:chebyshev-inequality, số $Y N_r$ thuộc đoạn từ $1 - \frac{1}{2e}$ đến $1 + \frac{1}{2e}$ với xác suất ít nhất là $\frac34$. Khi đó $1/Y$ sai khác $N_r$ không quá $\frac{1}{2e - 1} N_r \leq \frac1e N_r$.
:::

Sau $t_{\mathrm{mix}}(\varepsilon)$ bước (@def:mixt-mixing-time), phân phối của xích cách phân phối đều không quá $\varepsilon$. Vậy phương pháp này cần một cận tốt cho thời gian trộn. Theo @thm:mixt-spectral-bounds và @thm:mixt-cheeger, chỉ cần độ dẫn (@def:mixt-conductance) ít nhất là $1/p(r)$ với một đa thức $p$ nào đó: từ mỗi tập có không quá một nửa số cặp ghép, phải có đủ nhiều bước di chuyển dẫn ra ngoài.

::: check chk:shrp-link-chains
1. Đường đi có bốn cạnh có bao nhiêu cặp ghép? Tỉ số cuối cùng $\rho_4$ bằng bao nhiêu nếu $e_4$ là một cạnh ở đầu mút?
2. Cho $N_i$ chỉ đếm các cặp ghép hoàn hảo của đồ thị có các cạnh $e_1, \dots, e_i$. Vì sao chứng minh hỏng?
:::
