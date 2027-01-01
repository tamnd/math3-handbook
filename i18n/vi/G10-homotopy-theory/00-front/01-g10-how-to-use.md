---
title: Cách dùng cuốn sách này
source: content/G10-homotopy-theory/00-front/01-g10-how-to-use.md
source_hash: "5ddaa58d"
translator: agent
reviewed_by: ""
---

Ánh xạ Hopf $\eta \colon S^3 \to S^2$ gửi một điểm $(z_1, z_2)$ của mặt cầu đơn vị trong $\mathbb{C}^2$ đến đường thẳng $[z_1 : z_2]$. Mỗi thớ của nó là một đường tròn, và hai thớ bất kỳ móc vào nhau. Đồng điều không thấy được ánh xạ này: nó cảm sinh $0$ trên mọi nhóm đồng điều rút gọn, như mọi ánh xạ $S^3 \to S^2$. Nhưng $\eta$ không đồng luân với một ánh xạ hằng. G5 đã chứng minh điều này bằng tích cup trên không gian $\mathbb{C}P^2$, tức là $S^2$ với một ô $4$ chiều được dán bằng $\eta$. Cuốn sách này cho ánh xạ đó một chỗ đứng. Các ánh xạ bảo toàn điểm gốc $S^n \to X$, xét sai khác một phép đồng luân, tạo thành một nhóm $\pi_n(X)$, và $\eta$ là một phần tử sinh của $\pi_3(S^2) \cong \mathbb{Z}$. Các nhóm $\pi_{n+k}(S^n)$ khó tính. Không có công thức nào cho chúng, và các phép tính của cuốn sách này đạt tới $k = 3$ với mọi $n$, và $k = 6$ với $n$ lớn tại số nguyên tố $2$. @fig:g10-chapter-graph cho thấy mười một chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g10-chapter-graph {fig=g10-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này với tên rút gọn, trong các khung cho bốn phần. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó, nên Chương 11 dùng mọi chương trừ Chương 9. Chỉ những mũi tên không được cho bởi một đường đi khác theo các mũi tên mới được vẽ. Các Chương 1 đến 6 và 8 được tô màu chứa lộ trình ngắn nhất đến cột mốc, định lý Serre về các nhóm đồng luân của mặt cầu. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Cuốn G5 Tôpô đại số đã cho mỗi không gian đồng điều và đối đồng điều của nó. Các nhóm này dễ tính từ các ô, nhưng chúng quên nhiều điều. Các nhóm đồng luân nhớ nhiều hơn, và chúng khó tính. Cuốn sách này nói về các công cụ tính chúng. Một thớ hóa liên hệ các nhóm đồng luân của ba không gian trong một dãy khớp dài. Các định lý của Whitehead và Hurewicz liên hệ các nhóm đồng luân với đồng điều. Các không gian Eilenberg-MacLane có một nhóm đồng luân khác không, và chúng biểu diễn đối đồng điều. Một tháp Postnikov dựng mỗi không gian từ các mảnh như vậy. Dãy phổ Serre tính đồng điều của một thớ hóa từ không gian đáy và thớ của nó. Các bình phương Steenrod là các phép toán trên đối đồng điều theo modulo $2$ mà tích cup không thấy được. Với các công cụ này, cuốn sách chứng minh định lý Serre. Định lý nói rằng $\pi_i(S^n)$ hữu hạn với $i > n$, trừ khi $n$ chẵn và $i = 2n - 1$, khi đó nhóm là $\mathbb{Z}$ cộng một nhóm hữu hạn. Định lý này là cột mốc của cuốn sách. Phần cuối đưa ra hai ngôn ngữ của lý thuyết đồng luân hiện đại, tập đơn hình cùng phạm trù mô hình, và phổ, và nó kết thúc với dãy phổ Adams.

Khi học xong cuốn sách, bạn có thể:

- tính các nhóm đồng luân từ các thớ hóa, các không gian phủ và các dãy khớp dài, chẳng hạn $\pi_n(S^3) \cong \pi_n(S^2)$ với $n \ge 3$, và $\pi_i(SO(n))$ ở các bậc nhỏ;
- xác định khi nào một ánh xạ là đẳng cấu trên các nhóm đồng luân hoặc các nhóm đồng điều thì là một tương đương đồng luân;
- dùng các định lý của Hurewicz, của Freudenthal, và của Blakers và Massey để tìm các nhóm đồng luân khác không đầu tiên của một không gian;
- biểu diễn đối đồng điều bằng các ánh xạ vào các không gian Eilenberg-MacLane, và phân tích một không gian thành một tháp Postnikov với các k-bất biến của nó;
- vận hành dãy phổ Serre với các tích, và tính $H^*(\Omega S^n)$, $H^*(K(\mathbb{Z}, n); \mathbb{Q})$ và $H^*(K(\mathbb{Z}/2, n); \mathbb{Z}/2)$;
- tính toán với các bình phương Steenrod và các hệ thức Adem, và chỉ ra rằng để có một ánh xạ $S^{2n-1} \to S^n$ với bất biến Hopf bằng một thì $n$ phải là một lũy thừa của $2$;
- chứng minh định lý Serre, và tính $\pi_{n+k}(S^n)$ với $k \le 3$;
- đọc và viết ngôn ngữ của tập đơn hình, phức Kan và phạm trù mô hình;
- tính toán với các phổ trong phạm trù đồng luân ổn định, và tính các thân ổn định cho đến thân thứ sáu tại số nguyên tố $2$ bằng dãy phổ Adams.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên sau đại học đã học xong G5 Tôpô đại số và A10 Đại số đồng điều. Nó cũng dành cho người lớn tự học ngoài trường đại học, cùng bạn bè hoặc trong một nhóm học. Các cuốn sách về sau về các lớp đặc trưng, lý thuyết phẫu thuật, K-lý thuyết đại số, phạm trù bậc cao và các nhóm đồng luân của mặt cầu bắt đầu từ nó. @sec:g10-where-next ở cuối cuốn sách nêu tên các cuốn đó.

Từ G5, bạn cần các Chương 1 đến 10. Chúng cho nhóm cơ bản và không gian phủ, và các phức CW với tính chất mở rộng đồng luân và xấp xỉ tế bào. Chúng cho đồng điều kỳ dị và đồng điều tế bào với phép cắt bỏ, đối đồng điều với định lý hệ số phổ dụng, và tích cup với công thức Künneth và bất biến Hopf. G5 không có các nhóm đồng luân bậc cao, và cuốn sách này bắt đầu từ đó. Từ A10, bạn cần các Chương 1, 2 và 5 cho phức, dãy khớp dài, Ext và Tor, và các Chương 8 và 9 cho dãy phổ. Cuốn sách này dùng dãy phổ của một phức có lọc, cặp khớp, sự hội tụ và định lý so sánh. Nó cũng dùng các ánh xạ cạnh, dãy năm số hạng, các trường hợp có hai hàng và hai cột, và các tích. Nó không chứng minh lại chúng.

Bao đóng các kiến thức cần có của cuốn sách này còn gồm G1 và F6, với A6, A4, A3, A2, A1, N3, N1, F3, F1 và các cuốn sách phổ thông. Từ G1, bạn cần không gian thương (Chương 3), các không gian compact và Hausdorff với bổ đề ống (Chương 5), và tôpô compact-mở với luật mũ (các Mục 12.3 và 12.4). Không gian vòng của Chương 1 và các không gian đường của Chương 2 dựa trên luật đó. Từ F6, bạn cần tiền bó và bổ đề Yoneda (Chương 4), giới hạn và đối giới hạn (Chương 5), phép liên hợp (Chương 6) và mở rộng Kan (Chương 11). Chương 4 của cuốn sách này dùng bổ đề Yoneda, và Chương 9 dùng cả bốn.

Hãy làm bài kiểm tra @sec:g10-are-you-ready trước. Bài mất khoảng một giờ. Mỗi đáp án ghi tên mục của G5, A10, F6 hoặc G1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời. Mục đầu tiên của mỗi chương đặt câu hỏi trên một ví dụ nhỏ.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một không gian mà bạn tính toán được bằng tay. Sau đó nó đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Phần lớn các chương kết thúc bằng một mục tính toán, với các chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/G10` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số của chúng với các giá trị mà bạn tính được bằng tay. Chương 1 tính bậc của một ánh xạ đơn hình giữa các mặt cầu và số móc nối của hai đa giác khép kín.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các nhóm đồng luân $\pi_n$ dưới tên `HomotopyGroup.Pi`, cùng chứng minh rằng chúng là nhóm và là nhóm abel với $n \ge 2$, và nó có H-không gian. Văn bản nêu tên định nghĩa trong Mathlib ở những chỗ có một định nghĩa như vậy, và mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Các quy tắc của cuốn sách

Cuốn sách giữ một vài quy tắc, và biết chúng thì có ích.

- Mỗi nhóm mới được tính trước hết trên một ví dụ nhỏ: một mặt cầu, một không gian xạ ảnh hoặc một không gian Eilenberg-MacLane có số chiều nhỏ. Mục tiếp theo liệt kê các ví dụ.
- Một con số mà một câu khẳng định đến từ một định lý có nhãn hoặc từ một chương trình của `examples/G10`.
- Mỗi dấu và mỗi phép phân bậc được cố định một lần, trong các bảng của mục “Ký hiệu và dấu” dưới đây. Mỗi chương kiểm tra các dấu của nó trên $S^1$, $S^2$ hoặc ánh xạ Hopf.
- Một không gian là một không gian tôpô và một ánh xạ là liên tục. Một không gian có điểm gốc có một điểm gốc, và các ánh xạ bảo toàn điểm gốc và các đồng luân bảo toàn điểm gốc giữ nguyên điểm đó. Văn bản nói những không gian nào phải là phức CW.
- Một thớ hóa là một thớ hóa Serre ở những chỗ văn bản không nói thớ hóa Hurewicz. Mục 2.2 định nghĩa cả hai.
- Trước mỗi chứng minh dài, văn bản đưa ra kế hoạch của nó trong khoảng bốn dòng. Các chứng minh dài gồm các dãy khớp của một cặp và của một thớ hóa, các định lý của Whitehead, Hurewicz và Brown, và cắt bỏ đồng luân. Chúng cũng gồm dãy phổ Serre với các tích của nó, các hệ thức Adem, định lý Serre và thân thứ ba.
- Một vài định lý được đánh dấu “chỉ phát biểu”. Từ này có nghĩa là cuốn sách đưa ra định lý cùng nguồn của nó và không chứng minh nó. Văn bản nói như vậy tại chỗ định lý xuất hiện, và không kết quả nào có chứng minh đầy đủ dựa trên một định lý chỉ phát biểu. Ví dụ là các lũy thừa Steenrod với các số nguyên tố lẻ và cấu trúc nhân của dãy phổ Adams.
- Từ “còn mở” luôn đi kèm một ngày, như trong “còn mở vào ngày 2027-01-01”. Một bài toán còn mở vào ngày đó có thể được giải sau này, và ngày đó cho bạn biết khẳng định đã cũ bao nhiêu.

## Kho ví dụ

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy tính toán trước khi đọc một định lý. Một kho cố định các không gian và các ánh xạ trở lại trong mọi chương.

- Các mặt cầu $S^n$, với một ô $0$ chiều và một ô $n$ chiều. Chương 1 chỉ ra rằng $\pi_i(S^n)$ tầm thường với $i < n$ và rằng bậc là một toàn ánh từ $\pi_n(S^n)$ lên $\mathbb{Z}$.
- Các không gian xạ ảnh $\mathbb{R}P^n$, $\mathbb{C}P^n$ và $\mathbb{H}P^n$, và các không gian thấu kính. Không gian phủ $S^n \to \mathbb{R}P^n$ cho $\pi_i(\mathbb{R}P^n) \cong \pi_i(S^n)$ với $i \ge 2$, theo Chương 1.
- Các ánh xạ Hopf $S^3 \to S^2$, $S^7 \to S^4$ và $S^{15} \to S^8$, với các đường tròn, các mặt cầu $3$ chiều và các mặt cầu $7$ chiều làm các thớ. Chương 2 biến chúng thành các thớ hóa.
- Tổng nêm $S^1 \vee S^n$. Không gian phủ phổ dụng của nó là một đường thẳng với một mặt cầu tại mỗi số nguyên. Vì vậy, theo các Chương 1 và 3, $\pi_n(S^1 \vee S^n)$ không hữu hạn sinh với $n \ge 2$.
- Các nhóm $SO(n)$, $U(n)$ và $SU(2)$. Nhóm $SU(2)$ là mặt cầu $S^3$, và nhóm $SO(3)$ là $\mathbb{R}P^3$.
- Các không gian vòng $\Omega S^n$. Chương 1 chỉ ra rằng $\pi_i(\Omega X) \cong \pi_{i+1}(X)$, và Chương 6 tính đồng điều của $\Omega S^n$.
- Các không gian Eilenberg-MacLane $K(\mathbb{Z}, n)$ và $K(\mathbb{Z}/2, n)$, với một nhóm đồng luân khác không. Đường tròn là một $K(\mathbb{Z}, 1)$, và $\mathbb{C}P^\infty$ là một $K(\mathbb{Z}, 2)$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong số chúng. Sau đó hãy hỏi chứng minh tổng quát phải làm gì mà ví dụ không cho thấy. Văn bản cũng làm như vậy.

Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Hình bát diện, xem như một phép tam giác phân của $S^2$, và ánh xạ đổi dấu một tọa độ cho bậc $-1$. Hai thớ của ánh xạ Hopf, xem như các đa giác khép kín trong $\mathbb{R}^3$, cho số móc nối $\pm 1$.

## Ký hiệu và dấu

Bảng này cố định các chữ cái của cuốn sách. Ở chỗ một chữ cái có hai nghĩa, văn bản nói nó dùng nghĩa nào.

| Chữ cái | Ý nghĩa | Ghi chú |
| --- | --- | --- |
| $X, Y, Z, W$ | các không gian; ở các Chương 10 và 11 cũng là các phổ | văn bản nói là cái nào |
| $A, B, C$ | các không gian con của một cặp hoặc một bộ ba không gian | $B$ cũng là không gian đáy của một thớ hóa |
| $x_0, y_0, *$ | các điểm gốc | $*$ cũng là một không gian có một điểm |
| $I^n, \partial I^n, J^{n-1}$ | hình lập phương, biên của nó, và bao đóng của $\partial I^n$ trừ đi mặt $I^{n-1} \times 0$ | như trong Hatcher [@hatcher2002, Section 4.1] |
| $\pi_n(X, x_0), \pi_n(X, A, x_0)$ | các nhóm đồng luân, các nhóm đồng luân tương đối | $\pi_n(X)$ khi điểm gốc không quan trọng |
| $[X, Y], [X, Y]_*$ | các lớp đồng luân tự do và các lớp đồng luân bảo toàn điểm gốc của các ánh xạ | |
| $\Sigma X, \Omega X, PX$ | phép treo rút gọn, không gian vòng, không gian các đường đi bắt đầu tại $x_0$ | $SX$ là phép treo không rút gọn của G5 |
| $X \wedge Y, X \vee Y, X_+$ | tích smash, tổng nêm, $X$ thêm một điểm gốc rời | |
| $E, B, F, p$ | không gian toàn phần, không gian đáy, thớ và phép chiếu của một thớ hóa | $F_b = p^{-1}(b)$ |
| $C_f, M_f$ | nón ánh xạ và trụ ánh xạ | $M_f$ như trong @def:htpy-mapping-cylinder |
| $K(G, n), \iota_n$ | không gian Eilenberg-MacLane, và lớp cơ bản của nó trong $H^n(K(G, n); G)$ | |
| $M(G, n)$ | không gian Moore | |
| $X_n, X\langle n \rangle$ | tầng thứ $n$ của một tháp Postnikov, phủ $n$-liên thông | |
| $E_r^{p,q}, E^r_{p,q}, d_r$ | các trang của các dãy phổ đối đồng điều và đồng điều | bảng tiếp theo |
| $\mathcal{C}$ | một lớp Serre các nhóm abel | |
| $Sq^i, \mathcal{A}$ | các bình phương Steenrod, đại số Steenrod theo modulo $2$ | |
| $\eta, \nu, \sigma$ | các lớp của các ánh xạ Hopf $S^3 \to S^2$, $S^7 \to S^4$ và $S^{15} \to S^8$, và các ảnh ổn định của chúng | |
| $\pi_k^s$ | thân ổn định thứ $k$, $\pi_{n+k}(S^n)$ với $n > k + 1$ | |
| $\Delta[n], \partial\Delta[n], \Lambda^n_k$ | $n$-đơn hình chuẩn xem như một tập đơn hình, biên của nó, sừng thứ $k$ của nó | $\Delta^n$ là đơn hình tôpô |
| $\Sigma^\infty X, S, HG$ | phổ treo, phổ mặt cầu, phổ Eilenberg-MacLane | |

Bảng thứ hai cố định các dấu và các phép phân bậc.

| Lựa chọn | Giá trị |
| --- | --- |
| Luật nhóm trong $\pi_n$ | $(f + g)(s_1, \ldots, s_n)$ dùng $f$ khi $s_1 \le \tfrac12$ và dùng $g$ khi $s_1 \ge \tfrac12$ |
| Các lớp tương đối | các ánh xạ $(I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$; ánh xạ biên $\pi_n(X, A) \to \pi_{n-1}(A)$ hạn chế lên $I^{n-1} \times 0$ |
| Phép treo | $\Sigma X$ là một thương của $I \times X$, với tọa độ mới đứng trước; $E \colon \pi_i(X) \to \pi_{i+1}(\Sigma X)$ gửi lớp của $f$ đến lớp của $(t, s) \mapsto t \wedge f(s)$ |
| Các mặt cầu | $S^{n+1} = \Sigma S^n$ theo quy tắc này, và bậc cho $\pi_n(S^n) \cong \mathbb{Z}$ với $\iota_n = [\mathrm{id}] \mapsto 1$ |
| Các vòng | $[\Sigma X, Y]_* \cong [X, \Omega Y]_*$ gửi $f$ đến ánh xạ $x \mapsto (t \mapsto f(t \wedge x))$ |
| Ánh xạ nối của một thớ hóa | $\pi_n(B) \cong \pi_n(E, F) \to \pi_{n-1}(F)$; Mục 2.8 so sánh nó với ánh xạ $\Omega B \to F$ nâng một vòng và lấy điểm cuối của nó |
| Các dãy phổ đối đồng điều | $d_r \colon E_r^{p,q} \to E_r^{p+r, q-r+1}$, như trong @def:spsq-spectral-sequence, với lọc giảm của @def:dbcx-filtered |
| Các dãy phổ đồng điều | $d^r \colon E^r_{p,q} \to E^r_{p-r, q+r-1}$, với một lọc tăng |
| Các tích trong dãy phổ Serre | trên $E_2$, tích bằng $(-1)^{qs}$ nhân với tích cup của $H^p(B; H^q(F))$ và $H^s(B; H^t(F))$, như trong Hatcher [@hatcherss, Section 1.2] |
| Phân bậc Adams | $d_r \colon E_r^{s,t} \to E_r^{s+r, t+r-1}$, và thân là $t - s$ |

Tích của các không gian chỉ xuất hiện trong ba trường hợp:

- tích với một không gian compact như $I$, $I^n$, $S^n$ hoặc một phức CW hữu hạn;
- tích của hai phức CW có đếm được ô;
- tích smash với một phức CW hữu hạn.

Trong các trường hợp này, tích của hai phức CW là một phức CW với các ô tích. Luật mũ của G1 áp dụng được khi thừa số di chuyển là compact địa phương và Hausdorff, như trong trường hợp thứ nhất. Các không gian sinh compact chỉ xuất hiện ở Chương 9.

Một tham chiếu như “G5, Mục 8.2” chỉ đến một mục của G5. Một phát biểu được đánh số của một cuốn sách trước được trích dẫn theo nhãn của nó, và tên cuốn sách đứng trước nhãn ở những chỗ không rõ là cuốn sách nào.

## Bốn phần

Phần I, các Chương 1 đến 3, nói về các nhóm đồng luân và các thớ hóa. Chương 1 định nghĩa các nhóm $\pi_n$ bằng các ánh xạ từ hình lập phương, đổi điểm gốc, và tính các nhóm của tích và của không gian phủ. Nó dựng các nhóm tương đối với dãy khớp của một cặp, không gian vòng và phép treo rút gọn, H-không gian và tích Whitehead. Chương 2 định nghĩa các thớ hóa Serre và các thớ hóa Hurewicz, chứng minh dãy khớp dài của một thớ hóa, và áp dụng nó cho các phân thớ Hopf và cho các nhóm $SO(n)$ và $U(n)$. Nó biến mỗi ánh xạ thành một thớ hóa, và nó dựng các dãy Puppe của các đối thớ hóa và các thớ hóa. Chương 3 chứng minh định lý Whitehead, xấp xỉ CW, cắt bỏ đồng luân, định lý treo Freudenthal, và các định lý Hurewicz tuyệt đối và tương đối, và nó dựng các không gian Moore.

Phần II, các Chương 4 và 5, nói về các không gian được dựng từ các nhóm đồng luân của chúng. Chương 4 dựng các không gian Eilenberg-MacLane $K(G, n)$ và chứng minh rằng chúng duy nhất sai khác một tương đương đồng luân. Nó chỉ ra rằng chúng biểu diễn đối đồng điều, và nó chứng minh định lý biểu diễn được Brown. Chương 5 dựng các tháp Postnikov với các k-bất biến của chúng, các tháp Whitehead và các tháp Moore-Postnikov, và nó dùng chúng cho lý thuyết vật cản.

Phần III, các Chương 6 đến 8, nói về dãy phổ và các phép toán. Chương 6 dựng dãy phổ Serre với hệ số địa phương và các tích, tính đồng điều của các không gian vòng của mặt cầu, và chứng minh các định lý của Serre về các lớp nhóm. Chương 7 định nghĩa các bình phương Steenrod, chứng minh các hệ thức Adem, và tính đối đồng điều của $K(\mathbb{Z}/2, n)$. Nó chỉ ra rằng bất biến Hopf bằng một đòi hỏi một lũy thừa của $2$. Chương 8 chứng minh định lý Serre và tính ba thân đầu tiên. Nó kết thúc với phép dựng James của $\Omega \Sigma X$.

Phần IV, các Chương 9 đến 11, nói về lý thuyết đồng luân tổ hợp và lý thuyết đồng luân ổn định. Chương 9 định nghĩa tập đơn hình, hiện thực hình học và phức kỳ dị, phức Kan và phạm trù mô hình, và nó đưa ra các cấu trúc mô hình trên các không gian và trên các tập đơn hình. Chương 10 dựng các phổ và phạm trù đồng luân ổn định, với các dãy đối thớ của nó và các lý thuyết đồng điều mà các phổ cho. Chương 11 dựng dãy phổ Adams từ Ext trên đại số Steenrod, và nó tính các thân ổn định $0$ đến $6$ tại số nguyên tố $2$.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến. Mỗi lộ trình cũng gồm mục mở đầu $x.1$ của mỗi chương mà nó đi vào, và danh sách không nhắc lại các mục mở đầu này. Mục tính toán ở cuối một chương không bao giờ cần thiết, nhưng nó có ích.

- Lộ trình ngắn nhất đến cột mốc, định lý Serre. Phần I: các Mục 1.2 đến 1.6, 2.2 đến 2.7 và 3.2 đến 3.6. Phần II: các Mục 4.2 đến 4.5, 5.2 và 5.5. Phần III: các Mục 6.2 đến 6.4, 6.6 đến 6.8, 8.2 và 8.3.
- Thân thứ ba $\pi_{n+3}(S^n)$. Phần I: các Mục 1.2 đến 1.6, 1.8, 2.2 đến 2.8 và 3.2 đến 3.6. Phần II: các Mục 4.2 đến 4.5, 4.7, 5.2 và 5.5. Phần III: các Mục 6.2 đến 6.4, 6.6, 6.7, 7.2 đến 7.4, 7.6, 7.7, 8.2 và 8.4 đến 8.7.
- Phép dựng James và $\Omega \Sigma X$. Phần I: các Mục 1.2, 1.3, 1.5 đến 1.8, 2.2, 2.3, 2.5, 2.6 và 3.2 đến 3.7. Phần III: các Mục 6.2, 6.3 và 8.8.
- Tháp Postnikov và vật cản. Phần I: các Mục 1.2 đến 1.6, 2.2 đến 2.5, 2.7, 2.8 và 3.2 đến 3.7. Phần II: các Mục 4.2 đến 4.5, 5.2 đến 5.4, 5.6 và 5.8.
- Bình phương Steenrod và đối đồng điều của $K(\mathbb{Z}/2, n)$. Phần I: các Mục 1.2 đến 1.6, 1.8, 2.2 đến 2.7 và 3.2 đến 3.6. Phần II: các Mục 4.2 đến 4.5 và 4.7. Phần III: các Mục 6.2 đến 6.4, 6.6, 7.2 đến 7.4, 7.6 và 7.7.
- Tập đơn hình và phạm trù mô hình. Phần I: các Mục 1.2, 1.3, 1.5, 2.2, 3.2 và 3.3. Phần IV: các Mục 9.2 đến 9.8.
- Phổ và phạm trù đồng luân ổn định. Phần I: các Mục 1.2 đến 1.6, 1.8, 2.2 đến 2.7 và 3.2 đến 3.6. Phần II: các Mục 4.2 đến 4.5 và 4.7. Phần III: các Mục 6.2 đến 6.4, 6.6, 7.2 đến 7.4 và 7.7. Phần IV: các Mục 10.2 đến 10.4 và 10.6 đến 10.8.
- Dãy phổ Adams và các thân $0$ đến $6$. Phần I: các Mục 1.2 đến 1.6, 1.8, 2.2 đến 2.8 và 3.2 đến 3.6. Phần II: các Mục 4.2 đến 4.5, 4.7, 5.2 và 5.5. Phần III: các Mục 6.2 đến 6.4, 6.6 đến 6.8, 7.2 đến 7.7 và 8.2 đến 8.7. Phần IV: các Mục 10.2 đến 10.7 và 11.2 đến 11.7.
- Một khóa học một học kỳ. Phần I: các Mục 1.2 đến 1.8, 2.2 đến 2.8 và 3.2 đến 3.8. Phần II: các Mục 4.2 đến 4.8 và 5.2 đến 5.5.
