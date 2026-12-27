---
title: "Các nhóm con Hall làm cho một nhóm giải được"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/06-schz-converse.md
source_hash: "cdf19771"
translator: agent
reviewed_by: ""
---

Định lý Hall có một định lý đảo. Nếu một nhóm có đủ nhiều nhóm con Hall, thì nó giải được. Vậy các nhóm con bị thiếu của $A_5$ không phải là ngẫu nhiên: một nhóm không giải được phải thiếu một số nhóm con ấy. Chứng minh dựa trên định lý Burnside cho hai số nguyên tố, mà A8 chứng minh bằng các đặc trưng, và dựa trên một bổ đề về ba nhóm con giải được.

## Ba nhóm con giải được

::: lemma lem:schz-three-subgroups (Bổ đề Wielandt về ba nhóm con giải được) {lean="none: không có trong Mathlib"}
Cho $H_1$, $H_2$ và $H_3$ là các nhóm con giải được của một nhóm hữu hạn $G$, với các chỉ số $|G : H_i|$ đôi một nguyên tố cùng nhau. Khi đó $G$ giải được.
:::

::: proof
Ta quy nạp theo $|G|$. Nếu $H_1 = 1$, thì $|G|$ nguyên tố cùng nhau với $|G : H_2|$. Chỉ số này là ước của $|G|$, nên nó bằng 1, và $G = H_2$ giải được.

Cho $H_1 \ne 1$, và cho $M$ là một nhóm con chuẩn tắc tối tiểu của $H_1$. Vì $H_1$ giải được, $M$ là một $p$-nhóm với một số nguyên tố $p$. Kế hoạch là chứng minh rằng $M$ cùng với mọi liên hợp của nó nằm trong $H_2$ hoặc trong $H_3$.

Số nguyên tố $p$ không thể là ước của cả $|G : H_2|$ và $|G : H_3|$. Ta có thể giả sử nó không là ước của $|G : H_2|$. Theo @lem:schz-coprime-index, $G = H_1H_2$ và $|H_1 : H_1 \cap H_2| = |G : H_2|$. Vậy $H_1 \cap H_2$ chứa một $p$-nhóm con Sylow của $H_1$. $p$-nhóm con chuẩn tắc $M$ của $H_1$ nằm trong mọi $p$-nhóm con Sylow của $H_1$. Do đó $M \le H_2$.

Cho $g \in G$. Vì $G = H_2H_1$, ta viết được $g = h_2h_1$ với $h_i \in H_i$. Khi đó $gMg^{-1} = h_2Mh_2^{-1} \le H_2$. Vậy nhóm con $N$ sinh bởi mọi liên hợp của $M$ nằm trong $H_2$. Nó chuẩn tắc trong $G$, khác 1 và giải được.

Trong $G/N$, các nhóm con $H_iN/N$ giải được. Các chỉ số của chúng là ước của các chỉ số $|G : H_i|$, nên chúng đôi một nguyên tố cùng nhau. Theo giả thiết quy nạp, $G/N$ giải được. Vậy $G$ giải được theo @thm:solv-closure.
:::

Hai nhóm con thì không đủ. Trong $A_5$, các nhóm con $A_4$ và $D_5$ giải được, và các chỉ số 5 và 6 của chúng nguyên tố cùng nhau.

## Định lý đảo

::: theorem thm:schz-converse (Định lý đảo của định lý Hall) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn. Giả sử với mỗi số nguyên tố $p$ là ước của $|G|$, có một nhóm con cấp $|G|/p^a$, trong đó $p^a$ là lũy thừa lớn nhất của $p$ trong $|G|$. Khi đó $G$ giải được.
:::

::: proof
Cho $k$ là số các số nguyên tố là ước của $|G|$. Ta quy nạp theo $k$. Nếu $k \le 2$, thì $|G| = p^aq^b$, và $G$ giải được theo định lý Burnside, @thm:bpq-burnside.

Cho $k \ge 3$. Với mỗi số nguyên tố $p$ là ước của $|G|$, cho $H_p$ là một $p$-phần bù của $G$, tức là một nhóm con chỉ số $p^a$. Ta chứng minh rằng mỗi $H_p$ giải được. Cấp của nó có $k - 1$ ước nguyên tố. Cho $q$ là một trong số đó. Theo @lem:schz-coprime-index, chỉ số của $H_p \cap H_q$ trong $G$ là $|G : H_p|\,|G : H_q|$. Vậy chỉ số của nó trong $H_p$ là $|G : H_q|$, tức là lũy thừa lớn nhất của $q$ trong $|H_p|$. Do đó $H_p \cap H_q$ là một $q$-phần bù của $H_p$. Theo giả thiết quy nạp, $H_p$ giải được.

Bây giờ lấy ba trong số các nhóm con này. Các chỉ số của chúng là lũy thừa của ba số nguyên tố khác nhau. Theo @lem:schz-three-subgroups, $G$ giải được.
:::

::: corollary cor:schz-solvable-iff (Nhận biết nhóm giải được qua các nhóm con Hall) {lean="none: không có trong Mathlib"}
Với một nhóm hữu hạn $G$, các điều sau đây tương đương.

1. $G$ giải được.
2. $G$ có một $\pi$-nhóm con Hall với mỗi tập $\pi$ các số nguyên tố.
3. $G$ có một $p$-phần bù với mỗi số nguyên tố $p$.
:::

::: proof
Phần 1 kéo theo phần 2 theo @thm:schz-hall. Phần 3 là một trường hợp của phần 2. Theo @thm:schz-converse, phần 3 kéo theo phần 1.
:::

Định nghĩa của nhóm giải được nói về các nhóm con chuẩn tắc và các hoán tử. Phần 3 chỉ nói về cấp của các nhóm con.

::: example ex:schz-a5-gl32 (Những phần bù nào bị thiếu)
Nhóm $A_5$ có một 5-phần bù là $A_4$, nhưng không có 2-phần bù và không có 3-phần bù, vì các phần bù này sẽ có cấp 15 và 20. Nhóm $\mathrm{GL}_3(2)$ có cấp $168 = 8 \cdot 3 \cdot 7$ có một 7-phần bù cấp 24 và một 2-phần bù cấp 21, là chuẩn hóa tử của một 7-nhóm con Sylow. Theo @ex:schz-two-classes, có hai nhóm con Hall ứng với $\{2, 3\}$ không liên hợp với nhau, nên $\mathrm{GL}_3(2)$ không giải được theo @thm:schz-hall. Theo @thm:schz-converse, 3-phần bù cấp 56 phải bị thiếu.
:::

Có thể tránh dùng định lý Burnside hay không? Với $k = 2$, giả thiết của @thm:schz-converse chỉ nói rằng các nhóm con Sylow tồn tại, và điều này luôn đúng. Vậy định lý chứa định lý Burnside như một trường hợp đặc biệt, và mọi chứng minh của nó đều phải chứng minh định lý Burnside trên đường đi.

::: check chk:schz-converse
1. Vì sao phần thứ hai trong chứng minh của @thm:schz-converse cần $k \ge 3$?
2. Một nhóm cấp $4 \cdot 9 \cdot 25 = 900$ có các nhóm con cấp 36, 100 và 225. Chứng minh rằng nó giải được.
3. Chứng minh rằng $S_5$ có một 5-phần bù, và tìm mọi số nguyên tố $p$ mà $S_5$ không có $p$-phần bù.
:::
