---
title: "Cách dùng cuốn sách này"
source: content/A11-algebraic-groups/00-front/01-a11-how-to-use.md
source_hash: "8283b0fa"
translator: agent
reviewed_by: ""
---

Hãy lấy nhóm $\mathrm{SL}_2$ gồm các ma trận $2 \times 2$ có định thức $1$, và nhóm $\mathrm{PGL}_2$ gồm các ma trận khả nghịch $2 \times 2$ sai khác một vô hướng. Trên $\mathbb{C}$, ánh xạ $\mathrm{SL}_2 \to \mathrm{PGL}_2$ là toàn ánh, hạt nhân của nó là $\{\pm 1\}$, và vi phân của nó là một đẳng cấu đại số Lie. Hai nhóm có cùng các nghiệm và cùng nhóm Weyl. Trên một trường có đặc số $2$, hạt nhân chỉ có một điểm, vì $-1 = 1$, và ánh xạ là một song ánh trên các điểm. Nhưng nó vẫn không phải là một đẳng cấu. Trong đặc số $2$, ma trận đơn vị có vết $0$, nên nó nằm trong $\mathfrak{sl}_2$, và vi phân của ánh xạ gửi nó đến $0$. Vậy một nhóm là nhiều hơn tập các điểm của nó, và nhiều hơn đại số Lie và các nghiệm của nó. Cuốn sách này tìm dữ liệu xác định một nhóm reductive liên thông sai khác một đẳng cấu: dữ liệu nghiệm của nó. Với $\mathrm{SL}_2$, dữ liệu nghiệm là $(\mathbb{Z}, \{\pm 2\}, \mathbb{Z}, \{\pm 1\})$, và với $\mathrm{PGL}_2$ nó là $(\mathbb{Z}, \{\pm 1\}, \mathbb{Z}, \{\pm 2\})$. Cột mốc của cuốn sách là định lý sau: trên một trường đóng đại số, mỗi dữ liệu nghiệm rút gọn đến từ một nhóm reductive liên thông, và chỉ từ một nhóm như vậy sai khác một đẳng cấu. @fig:a11-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:a11-chapter-graph {fig=a11-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tên rút gọn. Mỗi hộp ghi tên phần của nó, và các hộp của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó.
:::

## Vì sao nên đọc

Một nhóm đại số tuyến tính là một nhóm ma trận được xác định bởi các phương trình đa thức: $\mathrm{GL}_n$, $\mathrm{SL}_n$, các nhóm symplectic, các nhóm trực giao, các nhóm ma trận tam giác trên, và các nhóm ma trận đường chéo. Các nhóm này có nghĩa trên mọi trường, cả trên một trường hữu hạn và trên một trường có đặc số $p$. Trên $\mathbb{F}_q$, các điểm của chúng cho phần lớn các nhóm đơn hữu hạn. Trên $\mathbb{R}$ và trên $\mathbb{C}$, chúng cho các nhóm Lie cổ điển. Trên một trường số, chúng mang số học.

A9 phân loại các đại số Lie nửa đơn trên $\mathbb{C}$ theo hệ nghiệm của chúng. Cuốn sách này làm điều tương tự cho các nhóm, trên mọi trường đóng đại số, trong mọi đặc số. Các chứng minh không thể dùng ánh xạ mũ hay giải tích, nên chúng dùng hình học: quỹ đạo, thương, đa tạp đầy đủ và điểm bất động. Câu trả lời mịn hơn hệ nghiệm. Dữ liệu nghiệm còn thấy được tâm của nhóm và nhóm cơ bản của nó, như ví dụ $\mathrm{SL}_2$ và $\mathrm{PGL}_2$ cho thấy. Sau phép phân loại, cuốn sách tìm các môđun đơn của một nhóm reductive trong đặc số $p$, nơi định lý Weyl về tính hoàn toàn khả quy không còn đúng. Ở cuối, cuốn sách rời trường đóng đại số và đếm các dạng của một nhóm trên một trường bất kỳ bằng đối đồng điều Galois.

Khi học xong cuốn sách, bạn có thể:

- viết đại số Hopf của một nhóm cổ điển, và tính đại số Lie của nó như hạt nhân của $G(k[\varepsilon]) \to G(k)$;
- phân biệt một lược đồ nhóm trơn với một lược đồ nhóm không trơn, với $\mu_p$ và $\alpha_p$ làm ví dụ;
- tìm thành phần đơn vị, phân tích Jordan và các phần tử lũy đơn của một nhóm đại số tuyến tính;
- tính nhóm các đặc trưng của một nhóm chéo hóa được, và các trọng của một xuyến trên một biểu diễn;
- dựng thương $G/H$, và chứng minh rằng $G/B$ là xạ ảnh;
- tìm các nhóm con Borel, các xuyến tối đại và nhóm Weyl của mỗi nhóm cổ điển;
- tính dữ liệu nghiệm của một nhóm reductive, và của nhóm đối ngẫu của nó;
- viết một ma trận của $\mathrm{GL}_n$ trong ô Bruhat của nó, và đếm các ô của $G/B$;
- quyết định hai nhóm reductive có đẳng cấu hay không từ dữ liệu nghiệm của chúng, và liệt kê các đẳng giống tâm giữa chúng;
- dựng nhóm Chevalley của một dữ liệu nghiệm từ một đại số Lie có cơ sở Chevalley;
- gọi tên các môđun đơn của một nhóm reductive theo trọng cao nhất của chúng, và tính các trường hợp nhỏ của định lý tích tenxơ Steinberg;
- phân loại các dạng của một nhóm bằng đối đồng điều Galois, và viết nhóm đối ngẫu Langlands của một nhóm cổ điển.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học đã học xong ba cuốn sách. Từ A9 Đại số Lie bạn cần các hệ nghiệm cùng các cơ sở của chúng, nhóm Weyl, các sơ đồ Dynkin và các ma trận Cartan (@sec:dynk-cartan-matrix). Bạn cũng cần các nghiệm của các đại số Lie cổ điển (@sec:rtsp-classical), dàn trọng và các môđun trọng cao nhất (@sec:hwm-weights), và công thức số chiều Weyl (@sec:wchf-dimension). Từ G7 Đa tạp đại số bạn cần các đa tạp afin và xạ ảnh, các cấu xạ, số chiều (@sec:vdim-cutting), không gian tiếp xúc (@sec:tspc-tangent) và tính đầy đủ của các đa tạp xạ ảnh (@sec:mrat-complete). Từ F14 Phạm trù monoidal bạn cần các lược đồ nhóm afin như các hàm tử và như các đại số Hopf (@sec:tnag-group-schemes), và các biểu diễn như các đối môđun (@sec:tnag-representations). Chương 1 nhắc lại các sự kiện này của F14 và thêm những sự kiện mà cuốn sách này cần.

Một số công cụ đến từ các cuốn sách trước. Từ A2 Đại số tuyến tính nâng cao bạn cần phân tích Jordan-Chevalley của một ma trận (@sec:minp-jordan-chevalley) và phép tam giác hóa đồng thời các ma trận giao hoán, trong Chương 3. Từ A3 Nhóm bạn cần các nhóm giải được và chuỗi dẫn xuất (@sec:solv-solvable), và tích nửa trực tiếp, trong Chương 5. Từ A5 Lý thuyết Galois bạn cần các trường hữu hạn và phép Frobenius của chúng (@sec:ffld-frobenius), trong các Chương 10 và 12, và định lý 90 của Hilbert, trong Chương 12. Từ A6 Môđun bạn cần bổ đề Nakayama, các môđun nửa đơn và định lý Skolem-Noether (@sec:csa-skolem-noether). Từ A7 Đại số giao hoán bạn cần định lý về không điểm (@sec:nlst-weak) và các vành địa phương chính quy, trong Chương 1. Từ A10 Đại số đồng điều bạn cần đối đồng điều nhóm ở các bậc thấp, các đồng cấu chéo và định lý 90 của Hilbert theo dạng của Noether (@sec:grco-galois), trong Chương 12.

Bao đóng của cuốn sách này chứa A1 đến A10, F1, F3, F6, F14, G1, G7, N1, N3 và các cuốn sách phổ thông S1 đến S21, S23 và S24. Cuốn sách không giả định các lược đồ không afin, các nhóm Lie hay các đa tạp khả vi. Không chứng minh nào dùng một ánh xạ mũ. Hãy làm bài kiểm tra @sec:a11-are-you-ready trước. Bài kiểm tra mất khoảng một giờ. Mỗi đáp án nêu tên mục của một cuốn sách trước dạy kỹ năng đó.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một mục mở đầu với một câu hỏi và một phép tính nhỏ trên một trong các ví dụ của kho dưới đây.
2. Mục tiêu và kiến thức cần có.
3. Các mục, nhiều nhất là chín. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải.
4. “Tự kiểm tra” ở cuối mỗi mục: ba câu hỏi ngắn, với đáp án ở cuối chương.
5. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu, và các sách khác.
6. Một bản tóm tắt, với một bảng các ký hiệu của chương.
7. Mười sáu bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục, và bốn sao (★★★★) là các bài khó hơn, mỗi bài lấy từ một nguồn mà lời giải nêu tên. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý tổng quát, hãy kiểm tra định lý trên $\mathrm{SL}_2$ hoặc trên ví dụ nhỏ nhất của kho. Sau khi đọc chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ các quy tắc sau.

- Mỗi ý tưởng mới bắt đầu bằng ví dụ nhỏ nhất. Mỗi chương tính toán với $\mathrm{SL}_2$ trước khi phát biểu một định lý tổng quát.
- Mỗi con số mà một câu khẳng định đều nằm trong một bảng, và một chương trình của `examples/A11` tính bảng đó.
- Trước mỗi chứng minh dài, văn bản nêu kế hoạch của nó trong bốn dòng, và chứng minh đi theo kế hoạch đó.
- Một định lý mà cuốn sách phát biểu nhưng không chứng minh được đánh dấu “chỉ phát biểu”, kèm nguồn của nó. Tại chỗ đó văn bản nói rằng định lý không được chứng minh ở đây.
- Từ “còn mở” luôn đi với một ngày. Một bài toán còn mở vào ngày đó theo các nguồn mà văn bản nêu tên. Văn bản không gọi một bài toán là còn mở nếu không có một ngày như vậy.

Hai kết quả có chứng minh đầy đủ dựa vào một định lý chỉ được phát biểu, và văn bản nói rõ điều này ở nơi chúng dùng đến. Kết quả thứ nhất là cột mốc. Chương 7 chứng minh phần lớn cấu trúc của một nhóm reductive có hạng nửa đơn $1$, và chỉ phát biểu phần cuối: nhóm dẫn xuất của một nhóm như vậy là $\mathrm{SL}_2$ hoặc $\mathrm{PGL}_2$. Chương này chứng minh phần đó cho mỗi nhóm của kho bằng một phép tính với ma trận. Định lý đẳng cấu của Chương 9 dùng phần này, nên nó dựa vào phần này. Kết quả thứ hai là định lý tích tenxơ Steinberg trong Chương 11, dựa vào một định lý của Curtis. Chương 11 chứng minh trường hợp $\mathrm{SL}_2$ mà không dùng định lý đó.

Các định lý chỉ phát biểu khác là các nhận xét, và không chứng minh nào dùng chúng. Đó là tính mở của ánh xạ thương $G \to G/H$, định lý triệt tiêu của Kempf, nguyên lý liên kết, và định lý đẳng giống trong đặc số $p$ cùng các đẳng giống đặc biệt của nó. Đó cũng là công thức tích cho đa thức Poincaré của một nhóm Weyl, và các định lý của Steinberg và của Kneser về đối đồng điều Galois. Hai định lý cuối là tính duy nhất của các dạng chẻ ra trên một trường không hoàn thiện, và phép phân loại các nhóm giả reductive. Cuốn sách chứng minh cấp của các nhóm Chevalley hữu hạn dưới dạng các tổng trên nhóm Weyl, và công thức cho đa thức Poincaré chỉ biến các tổng này thành các tích.

## Kho ví dụ

Các ví dụ như nhau xuất hiện suốt cuốn sách.

- Các nhóm có số chiều $1$: nhóm cộng tính $\mathbb{G}_a$ và nhóm nhân tính $\mathbb{G}_m$. Trong đặc số $p$ chúng có các nhóm con $\alpha_p$ và $\mu_p$, chỉ có một điểm nhưng không tầm thường.
- $\mathrm{GL}_2$, $\mathrm{SL}_2$ và $\mathrm{PGL}_2$, ba nhóm kiểu $A_1$.
- Nhóm tam giác trên $B_n$ và nhóm con $U_n$ của nó gồm các ma trận tam giác trên có đường chéo bằng $1$ trong $\mathrm{GL}_n$, cùng nhóm đường chéo $D_n$.
- $\mathrm{GL}_3$ và $\mathrm{SL}_3$, kiểu $A_2$.
- $\mathrm{Sp}_4$ và $\mathrm{SO}_5$, kiểu $C_2$ và $B_2$, có các dữ liệu nghiệm đối ngẫu với nhau.
- Nhóm kiểu $G_2$, mà Chương 10 dựng.

Bạn có thể kiểm tra một số con số ngay bây giờ. Ma trận Cartan của $A_2$ có định thức $3$, của $B_2$ có định thức $2$, và của $G_2$ có định thức $1$. Với một nhóm đơn liên, đây là cấp của $X/\mathbb{Z}\Phi$, mà Chương 7 tính. Nhóm Weyl của $B_2$ có một phần tử độ dài $0$, hai phần tử cho mỗi độ dài $1$, $2$ và $3$, và một phần tử độ dài $4$. Các nhóm hữu hạn có cấp $|\mathrm{SL}_2(\mathbb{F}_q)| = q(q^2 - 1)$ và $|\mathrm{Sp}_4(\mathbb{F}_q)| = q^4(q^2 - 1)(q^4 - 1)$, mà Chương 10 tìm từ phân tích Bruhat.

## Ký hiệu

Trong Chương 1, $k$ là một trường bất kỳ. Từ Chương 2 đến Chương 11, $k$ đóng đại số. Trong Chương 12, $k$ lại là một trường bất kỳ, $k^s$ là một bao đóng tách được và $\Gamma = \operatorname{Gal}(k^s/k)$. Chữ $p$ là số mũ đặc số của $k$: đặc số nếu nó dương, và $1$ nếu đặc số bằng $0$.

Từ Chương 2 trở đi, “nhóm đại số” có nghĩa là nhóm đại số tuyến tính. Một đa tạp là một đa tạp của G7: một đa tạp tựa xạ ảnh trên $k$, mà ta đồng nhất với tập các điểm của nó. “Lược đồ nhóm afin” có nghĩa như trong F14, và cuốn sách không bao giờ viết “lược đồ nhóm” cho một nhóm đại số tuyến tính. $\mathcal{O}(G)$ là đại số Hopf của một lược đồ nhóm afin $G$, và $k[X]$ là vành tọa độ của một đa tạp afin $X$. Với một nhóm đại số tuyến tính, chúng như nhau, $\mathcal{O}(G) = k[G]$. $\Delta$, $\varepsilon$ và $S$ là phép đối nhân, đối đơn vị và ánh xạ đối cực. Một biểu diễn của $G$ là một không gian vectơ hữu hạn chiều cùng một đồng cấu nhóm đại số $G \to \mathrm{GL}(V)$.

$G^\circ$ là thành phần đơn vị, $Z(G)$ là tâm, và $(G, G)$ là nhóm dẫn xuất. $\mathfrak{g} = \operatorname{Lie}(G)$ là đại số Lie, $d\varphi$ là vi phân của một cấu xạ $\varphi$ tại phần tử đơn vị, và $\operatorname{Ad}$ là biểu diễn phụ hợp. $g = g_s g_u$ là phân tích Jordan của một phần tử. $F$ là cấu xạ Frobenius và $G_{(r)}$ là hạt nhân của lũy thừa bậc $r$ của nó. $R(G)$ là căn và $R_u(G)$ là căn lũy đơn.

$T$ là một xuyến tối đại và $B \supseteq T$ là một nhóm con Borel, với $B = T \ltimes U$. $X(T)$ là nhóm các đặc trưng và $Y(T)$ là nhóm các đối đặc trưng. Milne và Springer viết $X^*(T)$ và $X_*(T)$. Cuốn sách viết $X(T)$ theo lối cộng: tổng $\chi + \chi'$ của hai đặc trưng là tích $t \mapsto \chi(t)\chi'(t)$. Một câu chuyển giữa hai cách viết sẽ nói rõ điều đó. Cặp ghép $\langle \chi, \lambda \rangle$ của $X(T)$ với $Y(T)$ là số nguyên $n$ với $\chi(\lambda(t)) = t^n$.

$\Phi$ là tập các nghiệm, $\Phi^+$ là các nghiệm dương, $\Delta$ là các nghiệm đơn, và $\Phi^\vee$ là các đối nghiệm. Từ Chương 7 trở đi, $\Delta$ không bao giờ có nghĩa là một phép đối nhân. Một dữ liệu nghiệm là $\Psi = (X, \Phi, Y, \Phi^\vee)$, với $\langle \alpha, \alpha^\vee \rangle = 2$ và phép phản xạ $s_\alpha(x) = x - \langle x, \alpha^\vee \rangle \alpha$. Các nghiệm dương là các nghiệm của $T$ trên $\operatorname{Lie}(B)$. Với $\mathrm{GL}_n$ và $B = B_n$, nghiệm $e_i - e_j$ là dương khi $i < j$. $W = N_G(T)/T$ là nhóm Weyl, $\ell(w)$ là độ dài, $w_0$ là phần tử dài nhất và $\rho$ là một nửa tổng các nghiệm dương, như trong A9. $U_\alpha$ là nhóm con nghiệm của $\alpha$, và $\Omega = U^- T U$ là ô lớn.

$H^0(\lambda)$ là môđun cảm sinh từ $\lambda$, $V(\lambda)$ là môđun Weyl và $L(\lambda)$ là môđun đơn có trọng cao nhất $\lambda$. Ở đây $H^0(\lambda)$ là không gian các $f \in k[G]$ với $f(gb) = \lambda(b)^{-1} f(g)$ với $b \in B^-$, nhóm con Borel đối, như trong sách của Jantzen. Với lựa chọn này, $H^0(\lambda) \ne 0$ khi và chỉ khi $\lambda$ trội, và khi đó $\lambda$ là trọng cao nhất của nó. Các sách khác dùng các dấu khác, và mỗi trích dẫn nói rõ nguồn của nó dùng dấu nào. $\mathrm{St}$ là môđun Steinberg. $\hat G$ là nhóm đối ngẫu Langlands và ${}^L G$ là nhóm $L$. Một tham chiếu như “A9, Định lý 9.4” chỉ đến một kết quả của A9.

## Năm phần

Phần I, gồm các Chương 1 đến 4, bàn về lược đồ nhóm và nhóm đại số. Chương 1 bàn về các lược đồ nhóm afin và đại số Hopf của chúng, với các hạt nhân Frobenius và định lý Cartier: trong đặc số $0$, mọi lược đồ nhóm afin kiểu hữu hạn đều trơn. Chương 2 định nghĩa các nhóm đại số tuyến tính, và chứng minh rằng thành phần đơn vị có chỉ số hữu hạn và mỗi quỹ đạo là mở trong bao đóng của nó. Chương này dựng đại số Lie và biểu diễn phụ hợp. Chương 3 chứng minh phân tích Jordan $g = g_s g_u$ trong mọi nhóm đại số, và nghiên cứu các nhóm lũy đơn. Chương 4 bàn về các nhóm chéo hóa được và các xuyến qua các đặc trưng của chúng, và chứng minh tính cứng của xuyến.

Phần II, gồm Chương 5 và 6, bàn về các nhóm giải được và các nhóm con Borel. Chương 5 dựng thương $G/H$ bằng định lý Chevalley. Chương này chứng minh định lý Lie-Kolchin, cấu trúc của các nhóm giải được liên thông, và định lý điểm bất động Borel. Chương 6 chứng minh rằng các nhóm con Borel liên hợp với nhau, rằng $G$ là hợp của các nhóm con Borel của nó, và rằng một nhóm con Borel là chuẩn hóa tử của chính nó. Chương này định nghĩa căn và các nhóm reductive.

Phần III, gồm Chương 7 và 8, bàn về cấu trúc của các nhóm reductive. Chương 7 nghiên cứu các nhóm có hạng nửa đơn $1$, dựng dữ liệu nghiệm của một nhóm reductive, và tìm các nhóm con nghiệm cùng các giao hoán tử của chúng. Chương 8 chứng minh phân tích Bruhat $G = \bigsqcup_{w \in W} BwB$, các tiên đề của Tits, ô lớn và các nhóm con parabolic.

Phần IV, gồm Chương 9 và 10, là phép phân loại. Chương 9 chứng minh định lý đẳng cấu: hai nhóm reductive liên thông có các dữ liệu nghiệm đẳng cấu thì đẳng cấu. Chứng minh đi qua các bộ ghim, các nhóm có hạng nửa đơn $2$ và phép trình bày Steinberg. Chương 10 dựng, cho mỗi hệ nghiệm, một đại số Lie có cơ sở Chevalley, một dạng $\mathbb{Z}$ của đại số bao phủ của nó, và từ đó các nhóm Chevalley. Chương này chứng minh định lý tồn tại: mỗi dữ liệu nghiệm rút gọn đến từ một nhóm reductive liên thông. Cùng với Chương 9, đây là cột mốc. Chương 10 cũng đếm các điểm của các nhóm Chevalley hữu hạn.

Phần V, gồm Chương 11 và 12, bàn về biểu diễn và số học. Chương 11 gọi tên các môđun đơn của một nhóm reductive theo trọng cao nhất của chúng. Chương này dựng các môđun Weyl, chứng minh tính hoàn toàn khả quy trong đặc số $0$, và bàn về định lý tích tenxơ Steinberg và môđun Steinberg trong đặc số $p$. Chương 12 bàn về phép hạ xuống Galois và các dạng của một nhóm, các xuyến trên một trường, các nhóm chẻ ra và các nhóm tựa chẻ ra, định lý Lang trên một trường hữu hạn, và nhóm đối ngẫu Langlands.

## Chương trình và Lean

Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/A11` của mã nguồn cuốn sách, kèm các phép kiểm thử để kiểm tra nó. Gói của Chương 1 là `examples/A11/hopf`. Nó làm việc với các đại số Hopf cho bởi phần tử sinh và hệ thức trên $\mathbb{Q}$ và trên $\mathbb{F}_p$. Nó kiểm tra các tiên đề trên các phần tử sinh, và tính số chiều của đại số Lie và của các hạt nhân Frobenius. Các gói sau tính các dữ liệu nghiệm, các ô Bruhat, các hằng số cấu trúc, các nhóm Chevalley trên các trường hữu hạn nhỏ và các đặc trưng của môđun. Các gói tính toán với số nguyên và phân số chính xác. Một chương trình tìm ra một trường hợp sai chứ không chứng minh một khẳng định, nên văn bản chứng minh mỗi khẳng định và dùng chương trình để kiểm tra.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc Lean. Thư viện của bộ sách dự định có một module cho mỗi chương của cuốn sách này. Trong phiên bản mà chúng tôi dùng, Mathlib có các đại số Hopf, lược đồ nhóm afin của một đại số Hopf giao hoán, và các nhóm ma trận $\mathrm{GL}_n$, $\mathrm{SL}_n$ và $\mathrm{Sp}_{2n}$. Nó cũng có các cặp ghép nghiệm và các dữ liệu nghiệm, và một cách dựng đại số Lie từ một hệ nghiệm. Nó không có nhóm đại số tuyến tính như một đa tạp, không có nhóm con Borel, không có thương của một nhóm đại số, không có phân tích Bruhat của một nhóm reductive và không có nhóm Chevalley.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Chương trình của @fig:a11-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi mục mà các mục của nó dùng. Mỗi lộ trình cũng chứa mục mở đầu của mỗi chương mà nó đi vào, và mục này không chứng minh gì mà một mục sau dùng đến.

- Lộ trình ngắn nhất tới cột mốc: các Mục 1.2 đến 1.7, 2.2 đến 2.7 và 3.2 đến 3.5. Rồi các Mục 4.2 đến 4.7, 5.2 đến 5.7 và 6.2 đến 6.6. Rồi các Mục 7.2 đến 7.6, 8.2 đến 8.4, 9.2 đến 9.6 và 10.2 đến 10.6. Lộ trình này chứng minh định lý đẳng cấu và định lý tồn tại trên một trường đóng đại số.
- Các trường khác: lộ trình ngắn nhất, rồi các Mục 12.2, 12.3 và 12.6. Lộ trình này dựng một nhóm chẻ ra cho mỗi dữ liệu nghiệm rút gọn trên một trường bất kỳ. Nó chứng minh rằng trên một trường hoàn thiện dữ liệu nghiệm xác định nhóm chẻ ra, và nó tìm các dạng tựa chẻ ra của một nhóm chẻ ra.
- Biểu diễn: lộ trình ngắn nhất, rồi các Mục 2.8 và 11.2 đến 11.7.
- Số học: lộ trình cho các trường khác, rồi các Mục 9.7, 12.4, 12.5, 12.7 và 12.8.
- Một khóa học một học kỳ: lộ trình ngắn nhất đi qua các Chương 1 đến 8. Chương 1 có thể là phần đọc cho sinh viên, với các định lý của nó được chấp nhận trên lớp.
