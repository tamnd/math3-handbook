---
title: "Hợp của các tập số thực nhỏ"
source: content/F9-forcing/09-martins-axiom/03-itma-category-measure.md
source_hash: "8b3a534b"
translator: agent
reviewed_by: ""
---

Giải tích có hai khái niệm về một tập số thực nhỏ. Một tập [[meagre-set|gầy]] là một hợp đếm được của các tập [[nowhere-dense-set|không đâu trù mật]] (@def:baire-meagre). Một tập có [[measure-zero|độ đo không]] có các phủ bằng khoảng mở với tổng độ dài nhỏ tùy ý (@def:leb-measure-zero). Cả hai khái niệm đều đóng với các hợp đếm được, và cả đường thẳng không nhỏ theo nghĩa nào trong hai nghĩa này (@thm:baire-category, @thm:leb-interval-not-null). Khi có $\mathrm{MA}(\kappa)$, chúng đóng với các hợp của $\kappa$ tập.

## Một phủ cho $\kappa$ điểm

Trước hết ta làm xong ví dụ của Mục 9.1. Cho $\varepsilon > 0$, và cho $\mathbb{I}_\varepsilon$ là tập mọi hợp hữu hạn của các khoảng mở có đầu mút hữu tỉ với tổng độ dài nhỏ hơn $\varepsilon$, trong đó $p \le q$ khi và chỉ khi $p \supseteq q$. Điều kiện lớn nhất là $\emptyset$.

::: example ex:itma-intervals (Tập mở của các hợp hữu hạn)
Poset $\mathbb{I}_\varepsilon$ đếm được, nên có ccc. Giả sử $\mathrm{MA}(\kappa)$ đúng, và cho $X$ là một tập gồm không quá $\kappa$ số thực. Với $x \in X$, tập $D_x = \{p : x \in p\}$ là trù mật. Cho $G$ là một bộ lọc gặp mỗi $D_x$, và đặt $U = \bigcup G$. Khi đó $U$ là tập mở và $X \subseteq U$.

Tập $U$ còn phủ những gì khác? Với một tập *compact* $C$ có độ đo không, tập $D_C = \{p : C \subseteq p\}$ cũng trù mật. Ta phủ $C$ bằng các khoảng mở có tổng độ dài nhỏ, và chỉ cần hữu hạn khoảng trong số đó là đủ. Vậy ta có thể phủ cùng một lúc $\kappa$ tập compact có độ đo không. Nhưng cho $N$ là một tập có độ đo không mà trù mật trong $\mathbb{R}$, chẳng hạn $\mathbb{Q}$. Không điều kiện nào nhận $N$ làm tập con, vì nếu một hợp hữu hạn các khoảng nhận một tập trù mật làm tập con, thì nó có tổng độ dài vô hạn. Với $N = \mathbb{Q}$, điều đó không gây hại gì, vì ta có thể xử lý từng điểm một. Với một tập $N$ có $2^{\aleph_0}$ điểm, ta không được phép làm như vậy: có quá nhiều tập $D_x$.
:::

Vậy với các tập có độ đo không bất kỳ, ta cần những điều kiện lớn hơn. Ta lấy các hợp vô hạn của các khoảng. Khi đó poset không đếm được, và ta phải chứng minh ccc.

## Độ đo

Với một tập mở $p \subseteq \mathbb{R}$ và với $\varepsilon > 0$, ta nói rằng $p$ là *$\varepsilon$-nhỏ* nếu ta có thể phủ $p$ bằng các khoảng mở $J_0, J_1, \dots$ với $\sum_k |J_k| < \varepsilon$. (Các khoảng rỗng được phép.) Nói bằng ngôn ngữ của lý thuyết độ đo, độ đo Lebesgue của $p$ nhỏ hơn $\varepsilon$. Ta chỉ cần đến các phủ.

::: lemma lem:itma-open-sets (Các tập mở có phủ nhỏ)
Cho $\varepsilon > 0$, và cho $\mathbb{A}_\varepsilon$ là tập mọi tập mở $\varepsilon$-nhỏ, trong đó $p \le q$ khi và chỉ khi $p \supseteq q$.

1. Poset $\mathbb{A}_\varepsilon$ có ccc.
2. Nếu $G$ là một bộ lọc trên $\mathbb{A}_\varepsilon$, thì ta có thể phủ $U = \bigcup G$ bằng các khoảng mở có tổng độ dài không vượt quá $\varepsilon$.
:::

::: proof
*Phần 1.* Cho $(p_\alpha)_{\alpha < \omega_1}$ là một họ các điều kiện. Với mỗi $\alpha$, chọn một phủ $(J^\alpha_k)_{k \in \omega}$ của $p_\alpha$ có tổng độ dài nhỏ hơn $\varepsilon$. Ta có thể kéo dài các khoảng này thêm một chút, nên có thể giả sử rằng các đầu mút của chúng là hữu tỉ. Với mỗi $n$, tổng độ dài của $n$ khoảng đầu tiên là một số $\ell_n < \varepsilon$. Khi $n$ tăng, $\varepsilon - \ell_n$ luôn lớn hơn một số dương cố định, và tổng độ dài của các khoảng khác tiến đến $0$. Vậy có một $n = n_\alpha$ với
$$ \sum_{k \ge n} |J^\alpha_k| < \tfrac{1}{2} \Bigl( \varepsilon - \sum_{k < n} |J^\alpha_k| \Bigr) . $$
Danh sách hữu hạn $(J^\alpha_k)_{k < n_\alpha}$ gồm các khoảng có đầu mút hữu tỉ. Chỉ có đếm được danh sách như vậy. Vậy có $\alpha \ne \beta$ với cùng một danh sách. Cho $\ell$ là tổng độ dài của danh sách này. Tập mở $p_\alpha \cup p_\beta$ được phủ bởi danh sách này, phần còn lại ứng với $\alpha$ và phần còn lại ứng với $\beta$. Tổng độ dài nhỏ hơn
$$ \ell + \tfrac{1}{2} (\varepsilon - \ell) + \tfrac{1}{2} (\varepsilon - \ell) = \varepsilon . $$
Vậy $p_\alpha \cup p_\beta$ là một điều kiện, và $p_\alpha$ và $p_\beta$ tương thích.

*Phần 2.* Tập mở $U$ là hợp của đếm được khoảng mở đôi một rời nhau $I_0, I_1, \dots$, là các thành phần của $U$. Ta chỉ ra rằng $\sum_{i < n} |I_i| \le \varepsilon$ với mỗi $n$. Khi đó các $I_i$ là phủ mà ta muốn có.

Với $i < n$, cho $K_i \subset I_i$ là một đoạn bị chặn. Tập compact $K = \bigcup_{i < n} K_i$ được phủ bởi các tập mở trong $G$. Vậy hữu hạn tập trong số đó đã phủ $K$. Vì $G$ là một bộ lọc, có một $p \in G$ nhận hữu hạn tập này làm tập con. Vậy $K \subseteq p$, và $K$ có một phủ bằng các khoảng mở $J_0, J_1, \dots$ có tổng độ dài nhỏ hơn $\varepsilon$. Ta khẳng định rằng $\sum_{i < n} |K_i| < \varepsilon$. Cho $[a, b]$ là đoạn nhỏ nhất nhận $K$ làm tập con. Đoạn này được phủ bởi các $J_k$ và bởi các khoảng trống mở nằm giữa các tập $K_i$ kề nhau. Theo @thm:leb-interval-not-null, tổng của các độ dài này ít nhất là $b - a$, và $b - a$ là tổng của các $|K_i|$ và của các khoảng trống. Độ dài của các khoảng trống triệt tiêu, và ta được khẳng định. Các $K_i$ có thể có độ dài gần $|I_i|$ tùy ý (hoặc lớn tùy ý, nếu $I_i$ không bị chặn). Vậy $\sum_{i < n} |I_i| \le \varepsilon$.
:::

Phần còn lại của phủ, đứng sau danh sách hữu hạn, có thể dài đến một nửa của phần độ dài còn trống. Vì thế hai phần còn lại đặt vừa cùng nhau. @fig:itma-null cho thấy hai điều kiện có cùng danh sách.

::: figure fig:itma-null {fig=f9-itma-null width=0.95}
Hai điều kiện có tổng độ dài nhỏ hơn $\varepsilon$. Chúng có chung các khoảng dài, và các khoảng này đến từ một tập đếm được các danh sách. Các phần còn lại thì ngắn và khác nhau. Mỗi phần còn lại ngắn hơn một nửa của phần độ dài còn trống, nên hợp của hai điều kiện lại là một điều kiện.
:::

::: theorem thm:itma-null (MA và độ đo không)
Giả sử $\mathrm{MA}(\kappa)$ đúng. Khi đó hợp của $\kappa$ tập số thực có độ đo không là một tập có độ đo không.
:::

::: proof
Cho các $N_\xi$ với $\xi < \kappa$ có độ đo không, và cho $\varepsilon > 0$. Với $\xi < \kappa$, đặt
$$ D_\xi = \{p \in \mathbb{A}_\varepsilon : N_\xi \subseteq p\} . $$
Tập này trù mật. Thật vậy, cho $q \in \mathbb{A}_\varepsilon$ có một phủ với tổng độ dài $t < \varepsilon$. Vì $N_\xi$ có độ đo không, tập này có một phủ bằng các khoảng mở với tổng độ dài nhỏ hơn $\varepsilon - t$. Cho $r$ là hợp của các khoảng này. Khi đó $q \cup r$ là một điều kiện nằm dưới $q$, và điều kiện này thuộc $D_\xi$.

Theo @lem:itma-open-sets, poset $\mathbb{A}_\varepsilon$ có ccc. Vậy $\mathrm{MA}(\kappa)$ cho một bộ lọc $G$ gặp mỗi $D_\xi$. Tập $U = \bigcup G$ nhận mỗi $N_\xi$ làm tập con, và ta có thể phủ $U$ bằng các khoảng mở có tổng độ dài không vượt quá $\varepsilon$. Điều đó đúng với mỗi $\varepsilon > 0$. Vậy $\bigcup_\xi N_\xi$ có độ đo không.
:::

Một tập có một điểm có độ đo không. Vậy khi có $\mathrm{MA}(\kappa)$, mỗi tập gồm $\kappa$ số thực có độ đo không, và câu hỏi 1 của Mục 9.1 có câu trả lời là có nếu MA đúng và CH sai. Định lý trên trả lời câu hỏi 2.

## Phạm trù

Với các tập không đâu trù mật, các lời hứa thuộc một loại khác. Ta xây dựng đếm được tập mở trù mật $U_0, U_1, \dots$. Một điều kiện nói rằng một số khoảng nào đó nằm trong một số tập $U_n$ nào đó, và hứa rằng một số $U_n$ sẽ không bao giờ gặp một số tập đóng nào đó.

::: theorem thm:itma-meager (MA và phạm trù)
Giả sử $\mathrm{MA}(\kappa)$ đúng. Khi đó hợp của $\kappa$ tập số thực gầy là một tập gầy.
:::

::: proof
Bao đóng của một tập không đâu trù mật là không đâu trù mật. Vậy mỗi tập gầy nằm trong một hợp đếm được của các tập đóng không đâu trù mật. Vì $\kappa \cdot \aleph_0 = \kappa$, chỉ cần chỉ ra khẳng định sau: nếu các $N_\xi$ với $\xi < \kappa$ là những tập đóng không đâu trù mật, thì $\bigcup_\xi N_\xi$ nằm trong một tập gầy.

Cho $B_0, B_1, \dots$ là một danh sách các khoảng mở khác rỗng có đầu mút hữu tỉ. Một điều kiện là một cặp $p = (s, F)$. Ở đây $s$ là một tập hữu hạn gồm các cặp $(n, m)$ số tự nhiên, và $F$ là một tập hữu hạn gồm các cặp $(n, \xi)$ với $n \in \omega$ và $\xi < \kappa$, sao cho
$$ \text{nếu } (n, m) \in s \text{ và } (n, \xi) \in F, \text{ thì } B_m \cap N_\xi = \emptyset . $$ {#eq:itma-promise}
Cặp $(n, m) \in s$ nói rằng “$B_m$ là một phần của $U_n$”. Cặp $(n, \xi) \in F$ nói rằng “$U_n$ không gặp $N_\xi$”. Đặt $(s', F') \le (s, F)$ nếu $s \subseteq s'$ và $F \subseteq F'$. Điều kiện lớn nhất là $(\emptyset, \emptyset)$.

*Tính chất ccc.* Nếu $(s, F)$ và $(s, F')$ là hai điều kiện có cùng $s$, thì $(s, F \cup F')$ là một điều kiện, và nó mở rộng cả hai. Chỉ có đếm được tập hữu hạn $s$. Vậy trong không đếm được điều kiện, có hai điều kiện tương thích.

*Mỗi $N_\xi$ được một lời hứa.* Với $\xi < \kappa$, cho $D_\xi$ là tập các điều kiện $(s, F)$ với $(n, \xi) \in F$ với một $n$ nào đó. Tập này trù mật: với $(s, F)$ cho trước, lấy một $n$ không xuất hiện trong $s$, và thêm $(n, \xi)$ vào $F$. Khi đó @eq:itma-promise không đòi hỏi thêm gì.

*Mỗi $U_n$ trù mật.* Với $n, k \in \omega$, cho $E_{n, k}$ là tập các điều kiện $(s, F)$ sao cho có một $m$ với $(n, m) \in s$ và $B_m \subseteq B_k$. Tập này trù mật. Thật vậy, với $(s, F)$ cho trước, cho $\xi_1, \dots, \xi_r$ là các số thứ tự với $(n, \xi_i) \in F$. Tập $N_{\xi_1}$ đóng và không đâu trù mật, nên $B_k \setminus N_{\xi_1}$ mở và khác rỗng. Ta tiếp tục với $N_{\xi_2}$, và sau $r$ bước, $B_k \setminus (N_{\xi_1} \cup \dots \cup N_{\xi_r})$ mở và khác rỗng. Vậy có một $B_m$ nào đó nằm trong tập này, và $(s \cup \{(n, m)\}, F)$ là một điều kiện.

Cho $G$ là một bộ lọc gặp $\kappa + \aleph_0 = \kappa$ tập trù mật này. Cho $U_n$ là hợp của mọi $B_m$ sao cho $(n, m) \in s$ với một $(s, F) \in G$ nào đó. Tập này mở, và nó trù mật vì $G$ gặp mỗi $E_{n, k}$. Cho $\xi < \kappa$. Khi đó có một $(s, F) \in G$ với $(n, \xi) \in F$ với một $n$ nào đó. Ta khẳng định rằng $U_n \cap N_\xi = \emptyset$. Cho $(n, m) \in s'$ với $(s', F') \in G$. Một mở rộng chung của $(s, F)$ và $(s', F')$ chứa cả hai cặp, nên $B_m \cap N_\xi = \emptyset$ theo @eq:itma-promise.

Vậy mỗi $N_\xi$ nằm trong một trong các tập $\mathbb{R} \setminus U_n$. Đây là đếm được tập đóng không đâu trù mật, và hợp của chúng là một tập gầy.
:::

Chứng minh chỉ dùng việc $\mathbb{R}$ có một cơ sở đếm được gồm các tập mở. Vậy định lý đúng trong mọi không gian metric có một cơ sở đếm được, chẳng hạn trong $2^\omega$ và trong $\omega^\omega$.

::: remark rem:itma-baire (Một định lý phạm trù mạnh hơn)
Theo @thm:baire-category, đường thẳng không phải là một tập gầy. Vậy khi có $\mathrm{MA}(\kappa)$, đường thẳng không phải là hợp của $\kappa$ tập gầy. Nhưng nó là hợp của $2^{\aleph_0}$ điểm. Ta lại thấy rằng $\kappa < 2^{\aleph_0}$.
:::

::: check chk:itma-category-measure
1. Chứng minh rằng $\mathbb{A}_\varepsilon$ có ccc không còn đúng ở chỗ nào nếu ta lấy toàn bộ các phủ, chứ không chỉ các danh sách hữu hạn, làm phần chung?
2. Trong chứng minh của @thm:itma-meager, vì sao ta không xây dựng một tập mở trù mật $U$ không gặp $N_\xi$ nào cả?
3. Giả sử $\mathrm{MA}(\kappa)$ đúng. Cho $X$ là một tập gồm $\kappa$ số thực. Trong các khẳng định sau, những khẳng định nào đúng: $X$ là tập gầy; $X$ là không đâu trù mật; $X$ có độ đo không; $\mathbb{R} \setminus X$ là trù mật?
4. Trong chứng minh của phần 1 của @lem:itma-open-sets, nếu không có thừa số $\frac{1}{2}$, thì điều gì sai trong tổng cuối cùng?
:::
