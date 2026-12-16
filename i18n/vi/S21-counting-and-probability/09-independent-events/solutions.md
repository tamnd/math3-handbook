---
title: Lời giải
source: content/S21-counting-and-probability/09-independent-events/solutions.md
source_hash: "336d6998"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:idp-definition
1. “Chẵn” là $\{2, 4, 6\}$ và “ít nhất là 5” là $\{5, 6\}$. Giao $\{6\}$ có xác suất $\frac{1}{6} = \frac{1}{2} \cdot \frac{1}{3}$. Chúng độc lập.
2. “Lá già” và “màu đen”: $\frac{2}{52} = \frac{1}{26} = \frac{1}{13} \cdot \frac{1}{2}$, độc lập. “Lá già” và “lá hình”: mỗi lá già là một lá hình, nên giao có xác suất $\frac{4}{52} = \frac{1}{13}$, nhưng $\frac{1}{13} \cdot \frac{12}{52} = \frac{3}{169}$. Chúng phụ thuộc.
3. $P(A \cap B) = 0.18$, $P(A \cup B) = 0.3 + 0.6 - 0.18 = 0.72$, và $P(A \cap B^{c}) = 0.3 \cdot 0.4 = 0.12$.
4. $P(\text{cả hai}) = \frac{2}{25} = 0.08$, nhưng $\frac{10}{25} \cdot \frac{10}{25} = 0.16$. Chúng phụ thuộc.
:::

::: answer chk:idp-disjoint
1. Xung khắc: $0.3 + 0.4 = 0.7$. Độc lập: $0.3 + 0.4 - 0.12 = 0.58$.
2. Không. Chúng xung khắc với xác suất mỗi biến cố là $\frac{1}{4}$, nên $P(\text{lá cơ} \cap \text{lá bích}) = 0$, nhưng tích là $\frac{1}{16}$.
3. Không. Nếu chúng độc lập, $P(A \cap B) = 0.42 > 0$, nên chúng có thể cùng xảy ra. Ngoài ra, nếu chúng xung khắc, $P(A \cup B)$ sẽ là $0.6 + 0.7 = 1.3 > 1$.
:::

::: answer chk:idp-repeat
1. $1 - \left(\frac{1}{2}\right)^6 = \frac{63}{64}$.
2. Cả ba lần chẵn: $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$. Đúng một mặt 6: ba đường đi, mỗi đường đi có xác suất $\frac{1}{6} \cdot \left(\frac{5}{6}\right)^2$, nên $3 \cdot \frac{25}{216} = \frac{75}{216} = \frac{25}{72}$.
3. Không. @ex:idp-pairwise cho thấy ba biến cố đôi một độc lập nhưng không độc lập toàn phần.
:::

::: answer chk:idp-systems
1. $0.95^4 \approx 0.815$.
2. $1 - 0.3 \cdot 0.4 = 0.88$.
3. Ta cần $0.5^n \le 0.01$. Vì $0.5^6 = \frac{1}{64} \approx 0.016$ và $0.5^7 = \frac{1}{128} \approx 0.0078$, ta cần 7 bộ phận.
:::

## Bài tập

::: solution exr:idp-test-die
(a) “Chẵn” $\cap$ “nguyên tố” $= \{2\}$, với xác suất $\frac{1}{6}$, nhưng $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$: phụ thuộc. (b) $\{1, 3, 5\} \cap \{3, 4, 5, 6\} = \{3, 5\}$, với xác suất $\frac{1}{3} = \frac{1}{2} \cdot \frac{2}{3}$: độc lập. (c) $\{3, 6\} \cap \{1, 2, 3, 4\} = \{3\}$, với xác suất $\frac{1}{6}$, nhưng $\frac{1}{3} \cdot \frac{2}{3} = \frac{2}{9}$: phụ thuộc.
:::

::: solution exr:idp-cards
(a) $\frac{1}{52} = \frac{1}{13} \cdot \frac{1}{4}$: độc lập. (b) Có 3 lá hình chất cơ: $\frac{3}{52} = \frac{12}{52} \cdot \frac{1}{4}$, độc lập. (c) Mỗi lá bích đều màu đen, nên $P(\text{lá bích} \cap \text{màu đen}) = \frac{1}{4}$, nhưng $\frac{1}{4} \cdot \frac{1}{2} = \frac{1}{8}$: phụ thuộc.
:::

::: solution exr:idp-numbers
$P(A \cap B) = 0.2$, $P(A \cup B) = 0.4 + 0.5 - 0.2 = 0.7$, $P(A^{c} \cap B) = 0.6 \cdot 0.5 = 0.3$ theo @thm:idp-complement, và $P(A \mid B) = P(A) = 0.4$ theo @thm:idp-news.
:::

::: solution exr:idp-check-table
Các nhóm là: cả hai 12, chỉ nhạc cụ 28, chỉ thể thao 18, không cái nào 42. Khi đó $P(\text{cả hai}) = 0.12 = 0.4 \cdot 0.3$, nên các biến cố độc lập. Ngoài ra $P(\text{thể thao} \mid \text{nhạc cụ}) = \frac{12}{40} = 0.3$ và $P(\text{thể thao} \mid \text{không nhạc cụ}) = \frac{18}{60} = 0.3$. Cả hai đều bằng $P(\text{thể thao})$, như @thm:idp-news nói.
:::

::: solution exr:idp-three-coins
(a) $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$. (b) $1 - \frac{1}{8} = \frac{7}{8}$. (c) Các kết quả HHT, HTH và THH, mỗi kết quả có xác suất $\frac{1}{8}$, nên đáp số là $\frac{3}{8}$.
:::

::: solution exr:idp-exclusive-or
(a) $0.4 + 0.3 = 0.7$. (b) $0.4 + 0.3 - 0.12 = 0.58$. Đáp số thứ nhất lớn hơn. Các biến cố độc lập có xác suất dương thì chồng lên nhau, và phần chung được đếm một lần, chứ không phải hai lần.
:::

::: solution exr:idp-series
$0.98^{20} \approx 0.668$, nên khoảng ba lần thì dây đèn hỏng một lần. Với các bóng đèn tốt hơn, $0.999^{20} \approx 0.980$.
:::

::: solution exr:idp-de-mere
(a) Ta cần $\left(\frac{5}{6}\right)^n < \frac{1}{2}$. Vì $\left(\frac{5}{6}\right)^3 \approx 0.579$ và $\left(\frac{5}{6}\right)^4 \approx 0.482$, đáp số là 4. (b) Ta cần $\left(\frac{35}{36}\right)^n < \frac{1}{2}$. Vì $\left(\frac{35}{36}\right)^{24} \approx 0.509$ và $\left(\frac{35}{36}\right)^{25} \approx 0.494$, đáp số là 25.
:::

::: solution exr:idp-complement-proof
$P(A^{c} \cap B^{c}) = 1 - P(A \cup B) = 1 - P(A) - P(B) + P(A) P(B) = (1 - P(A))(1 - P(B)) = P(A^{c}) \cdot P(B^{c})$.
:::

::: solution exr:idp-pairwise
Mỗi biến cố có xác suất $\frac{2}{4} = \frac{1}{2}$. Mỗi cặp chỉ gặp nhau tại $\{1\}$, nên mỗi cặp có $P = \frac{1}{4} = \frac{1}{2} \cdot \frac{1}{2}$. Nhưng $A \cap B \cap C = \{1\}$ có xác suất $\frac{1}{4}$, chứ không phải $\frac{1}{8}$. Vì vậy ba biến cố không độc lập toàn phần.
:::

::: solution exr:idp-trivial
Vì $A \cap A = A$, phép kiểm tra có dạng $P(A) = P(A)^2$, tức là $P(A)(1 - P(A)) = 0$. Điều này đúng khi và chỉ khi $P(A) = 0$ hoặc $P(A) = 1$.
:::

::: solution exr:idp-exam
Mỗi câu trả lời sai với xác suất $\frac{3}{4}$. (a) $\left(\frac{3}{4}\right)^{10} \approx 0.056$. (b) $\left(\frac{1}{4}\right)^{10} = \frac{1}{1\,048\,576} \approx 0.000\,000\,95$. (c) $1 - 0.056 = 0.944$, theo @thm:idp-at-least-one.
:::

::: solution exr:idp-parallel
Với $n$ cảm biến, tất cả cùng hỏng với xác suất $0.2^n$. Ta cần $0.2^n \le 0.001$. Vì $0.2^4 = 0.0016$ và $0.2^5 = 0.00032$, ta cần 5 cảm biến.
:::

::: solution exr:idp-dice-sum
Cho $N_s$ là số kết quả có tổng $s$, và $A$ là biến cố xúc xắc đỏ ra 6, với $P(A) = \frac{1}{6}$. Nếu $s \le 6$, thì $A$ và “tổng bằng $s$” không thể cùng xảy ra, và $P(\text{tổng } s) > 0$, nên chúng phụ thuộc theo @thm:idp-disjoint. Nếu $7 \le s \le 12$, giao là một kết quả duy nhất $(6, s - 6)$, nên tính độc lập có nghĩa là $\frac{1}{36} = \frac{1}{6} \cdot \frac{N_s}{36}$, tức là $N_s = 6$. Chỉ có $s = 7$ có 6 kết quả. Vì vậy tổng duy nhất là 7.
:::

::: hint exr:idp-system
Hãy tìm xác suất của mỗi khối trước: một chuỗi gồm hai bộ phận, hoặc một cặp bộ phận mắc song song.
:::

::: solution exr:idp-system
Hệ 1: mỗi chuỗi hoạt động với xác suất $0.9^2 = 0.81$, nên hệ hoạt động với xác suất $1 - 0.19^2 = 1 - 0.0361 = 0.9639$. Hệ 2: mỗi cặp hoạt động với xác suất $1 - 0.1^2 = 0.99$, nên hệ hoạt động với xác suất $0.99^2 = 0.9801$. Hệ 2 tin cậy hơn: nó có dự phòng ở mức từng bộ phận.
:::

::: hint exr:idp-first-six
Cho $a$ là đáp số. Nếu không người nào gieo được mặt 6 trong vòng thứ nhất, trò chơi bắt đầu lại, với Ana gieo trước.
:::

::: solution exr:idp-first-six
Ana thắng ở lần gieo đầu tiên với xác suất $\frac{1}{6}$. Cả hai cùng trượt trong vòng thứ nhất với xác suất $\frac{5}{6} \cdot \frac{5}{6} = \frac{25}{36}$, và khi đó trò chơi giống như lúc bắt đầu, do tính độc lập. Vì vậy
$$ a = \frac{1}{6} + \frac{25}{36} a, \quad \text{nên} \quad \frac{11}{36} a = \frac{6}{36}, \quad a = \frac{6}{11} \approx 0.545. $$
Ana có lợi thế vì cô ấy gieo trước.
:::

::: hint exr:idp-best-of-five
Hãy phân loại các trận thắng của đội A theo số ván. Ván cuối cùng của trận đấu luôn là một ván thắng của A.
:::

::: solution exr:idp-best-of-five
Viết $p = 0.6$ và $q = 0.4$. Trong 3 ván: $p^3 = 0.216$. Trong 4 ván: A thắng hai trong ba ván đầu rồi thắng ván thứ tư, trên 3 đường đi, nên $3 p^3 q = 0.2592$. Trong 5 ván: A thắng hai trong bốn ván đầu rồi thắng ván thứ năm. Có 6 cách chọn hai ván thắng trong bốn ván, nên $6 p^3 q^2 = 0.20736$. Tổng cộng, $0.216 + 0.2592 + 0.20736 = 0.68256$. Trận đấu có lợi cho đội mạnh hơn nhiều hơn so với một ván.
:::

::: hint exr:idp-mutual-n
Với (a), hãy lấy một nhóm các biến cố có chứa $A_1^{c}$, và viết $B$ là giao của các biến cố khác trong nhóm. Sau đó dùng $P(A_1^{c} \cap B) = P(B) - P(A_1 \cap B)$. Với (b), lặp lại (a) cho từng biến cố một.
:::

::: solution exr:idp-mutual-n
(a) Các nhóm không chứa $A_1^{c}$ đã thỏa mãn quy tắc tích. Lấy một nhóm $A_1^{c}, A_{i_1}, \ldots, A_{i_k}$ với $k \ge 1$, và đặt $B = A_{i_1} \cap \cdots \cap A_{i_k}$. Do tính độc lập toàn phần, $P(B) = P(A_{i_1}) \cdots P(A_{i_k})$ và $P(A_1 \cap B) = P(A_1) P(B)$. Vì vậy
$$ P(A_1^{c} \cap B) = P(B) - P(A_1) P(B) = P(A_1^{c}) \cdot P(A_{i_1}) \cdots P(A_{i_k}). $$
(b) Thứ tự của các biến cố không quan trọng, nên (a) cho phép ta thay bất kỳ một biến cố nào bằng phần bù của nó. Thay từng biến cố một. (c) Không biến cố nào xảy ra khi và chỉ khi mọi phần bù đều xảy ra. Theo (b), điều này có xác suất $(1 - P(A_1)) \cdots (1 - P(A_n))$. Lấy phần bù.
:::
