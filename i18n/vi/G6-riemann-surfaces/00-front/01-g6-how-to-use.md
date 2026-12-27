---
title: Cách dùng cuốn sách này
source: content/G6-riemann-surfaces/00-front/01-g6-how-to-use.md
source_hash: "55b7fdaf"
translator: agent
reviewed_by: ""
---

Căn bậc hai có hai giá trị tại mỗi điểm của mặt phẳng trừ 0, và không có cách chọn liên tục một trong hai giá trị đó trên một vòng quanh 0. Lấy hai bản sao của mặt phẳng, cắt mỗi bản dọc theo nửa trục thực dương, rồi dán bờ trên của mỗi vết cắt với bờ dưới của vết cắt kia. Trên mặt nhận được, hàm $\sqrt{z}$ có một giá trị tại mỗi điểm, và nó chỉnh hình. Đây là ý tưởng của Riemann năm 1851: một hàm nhiều giá trị là một hàm một giá trị trên một mặt khác. Đường cong $y^2 = x^5 - 1$ cho một mặt theo cùng cách đó, với hai lá trên mặt phẳng $x$ gặp nhau tại năm nghiệm của $x^5 = 1$ và tại $\infty$. Chương 2 đếm giống của nó bằng công thức Riemann-Hurwitz, $2g - 2 = 2 \cdot (-2) + 6$, nên $g = 2$. Chương 3 tìm trên nó hai vi phân chỉnh hình, $dx/y$ và $x \, dx/y$, và Chương 4 chứng minh rằng một mặt compact giống $g$ có đúng $g$ vi phân như vậy. Các hàm chỉ có cực điểm tại $\infty$, với cấp nhiều nhất là 3, là các hàm $a + bx$, và định lý Riemann-Roch của Chương 6 dự đoán số đếm này từ giống. Phương pháp của cả cuốn sách là như nhau: tính một đối tượng mới trên một mặt mà bạn vẽ được, rồi chứng minh định lý cho đối tượng đó trên mọi mặt compact. @fig:g6-chapter-graph cho thấy mười chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g6-chapter-graph {fig=g6-front-chapter-graph width=0.95}
Mười chương của cuốn sách, với tên ngắn, trong các khung ứng với bốn phần. Các Chương 1 đến 6 được tô bóng là phần lõi. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó, nên Chương 10 dùng các Chương 1 đến 6 và 9. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Chỉ những mũi tên không được cho bởi một đường đi khác theo các mũi tên mới được vẽ.
:::

## Vì sao nên đọc

N5 Giải tích phức làm việc trên các tập mở của mặt phẳng. Nhiều hàm của N5 không sống ở đó một cách tự nhiên: các hàm $\sqrt{z}$ và $\log z$ có nhiều giá trị, và các hàm eliptic của N5, Chương 13 là các hàm trên một hình xuyến. Mặt Riemann là một mặt trên đó giải tích phức vận hành được, vì các bản đồ của nó đổi cho nhau bằng các ánh xạ chỉnh hình. Trên một mặt Riemann compact, giải tích gặp tôpô của G5 và đại số của các đa thức. Số các vi phân chỉnh hình là giống, đại lượng mà G5 định nghĩa bằng tôpô. Định lý Riemann-Roch, cột mốc của cuốn sách, đếm các hàm phân hình có cực điểm cho trước từ giống và bậc của các cực điểm. Hệ quả của nó là mỗi mặt Riemann compact là đường cong của một hệ phương trình đa thức trong không gian xạ ảnh. Đa tạp Jacobi là một hình xuyến phức compact số chiều $g$ chứa mặt đó. Định lý đơn trị hóa cho thấy mỗi mặt Riemann là một thương của mặt cầu, mặt phẳng hoặc đĩa, nên phần lớn các mặt mang một mêtric có độ cong $-1$.

Khi học xong cuốn sách, bạn có thể:

- dựng một mặt Riemann từ các bản đồ, từ một đường cong phẳng hoặc từ một hàm đại số, và quyết định nó có compact hay không;
- tính bậc và các điểm rẽ nhánh của một ánh xạ chỉnh hình, và giống của một mặt bằng công thức Riemann-Hurwitz;
- viết một cơ sở của các vi phân chỉnh hình của một mặt siêu eliptic hay một đường cong phẳng trơn, và tính các thặng dư và các chu kỳ;
- giải thích vì sao một mặt Riemann compact mang các hàm phân hình khác hằng, qua các vi phân điều hòa và phân tích Hodge;
- tính ước của các hàm và các vi phân, các không gian $L(D)$, và ánh xạ của một mặt vào không gian xạ ảnh cho bởi một hệ tuyến tính;
- phát biểu và chứng minh định lý Riemann-Roch và đối ngẫu Serre, và dùng chúng để tìm các điểm Weierstrass;
- tính một ma trận chu kỳ, dựng đa tạp Jacobi, và quyết định bằng định lý Abel một ước bậc 0 có là ước của một hàm hay không;
- nhúng một mặt Riemann compact vào không gian xạ ảnh, tìm trường hàm của nó, và tính đường cong chính tắc của nó;
- phát biểu định lý đơn trị hóa, và phân loại các mặt Riemann theo phủ phổ dụng của chúng;
- tìm một miền cơ bản của một nhóm Fuchs, và tính giống, các điểm eliptic và các điểm nhọn của một đường cong modula.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong N5 Giải tích phức, G4 Đa tạp và G5 Tôpô đại số. Sách cũng dành cho người lớn tự học ngoài trường đại học, cùng bạn bè hay trong một nhóm học. Ba cuốn sách sau bắt đầu từ cuốn này: G15 Hình học phức, G31 Đa tạp hyperbolic chiều 3 và T7 Dạng modula. @sec:g6-where-next ở cuối sách nói mỗi cuốn lấy gì từ cuốn sách này.

Từ N5, bạn cần cả mười ba chương. Lộ trình đọc từ N5 đến cuốn sách này nêu phần lõi của nó, các Chương 1 đến 6, và các Chương 9 đến 13, cùng Mục 8.6. Cuốn sách này cũng dùng phần còn lại của các Chương 7 và 8. Chương 7 cho nguyên lý acgumen, dạng địa phương $z \mapsto z^k$ của một ánh xạ chỉnh hình và định lý ánh xạ mở, dùng cho các Chương 1 và 2. Chương 8 cho tính chất giá trị trung bình, nguyên lý cực đại, công thức Poisson, bài toán Dirichlet trong đĩa và nguyên lý Harnack, dùng cho các Chương 4 và 9. Chương 9 của N5 cho các ánh xạ Möbius và các tự đẳng cấu của đĩa và của nửa mặt phẳng, dùng cho các Chương 1, 9 và 10. Chương 10 cho định lý ánh xạ Riemann, dùng cho chứng minh định lý đơn trị hóa. Chương 11 cho định lý Mittag-Leffler, dùng cho Mục 6.3. Chương 12 cho thác triển giải tích và định lý đơn đạo, dùng cho Chương 1, và hàm theta, dùng cho Mục 7.7. Chương 13 cho hình xuyến $\mathbb{C}/\Lambda$, hàm $\wp$, nhóm modula và bất biến $j$, dùng cho gần như mọi chương.

Từ G4, bạn cần lộ trình lõi của nó, các Chương 1 đến 5 và 7 đến 9 cùng các Mục 10.1 đến 10.4, và thêm hai phần. Chương 6 cho các phân thớ vectơ với các hàm chuyển của chúng, dùng cho các phân thớ đường của Chương 5. Mục 10.7 cho định lý de Rham, dùng cho các chu kỳ của Mục 3.5 và phân tích Hodge của Mục 4.5. Mục 2.4 cũng dùng định lý rằng mỗi đa tạp trơn có một phép tam giác phân, định lý mà G4, Mục 4.8 phát biểu. Từ G5, bạn cần lộ trình của nó đến cuốn sách này: các Chương 1 đến 8, các Mục 9.1 đến 9.5 và 10.1 đến 10.3, và Chương 11. Lộ trình đó cho các không gian phủ, phép phân loại các mặt đóng, và nhóm đồng điều thứ nhất của một mặt với dạng giao của nó.

Bao đóng của cuốn sách này cũng chứa A1 đến A4, F1, F3, G1, N1, N2 và N3, và các tập phổ thông. Từ N2, bạn cần định lý hàm ẩn, dùng cho các đường cong phẳng của Mục 1.6, và định lý hàm ngược, dùng cho Mục 7.6, cả hai từ N2, Chương 8. Từ G1, bạn cần không gian quỹ đạo của Mục 3.5, dùng cho các thương của Mục 2.7. Từ N3, bạn cần phép bổ sung đầy đủ một không gian mêtric của Mục 3.5, dùng cho các dạng bình phương khả tích của Mục 4.3. Từ A3, bạn cần các nhóm abel tự do của Mục 8.2, dùng cho các ước của Chương 5. Từ A4, bạn cần trường các thương của Mục 3.5, và từ A2 là bậc của một mở rộng trường của Mục 1.7, dùng cho các trường hàm của Chương 8.

Hãy làm bài kiểm tra @sec:g6-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục của N5, G4 hoặc G5 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục bắt đầu bằng một mặt mà trên đó bạn có thể tính bằng tay. Sau đó mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài, như chứng minh định lý Riemann-Roch hay định lý đơn trị hóa, bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là việc thác triển một nghiệm của $F(x, y) = 0$ dọc một đường đi, giống của một mặt từ đơn đạo của nó, và giống của đường cong modula $X_0(N)$. Các chương trình nằm trong thư mục `examples/G6` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị mà bạn tính được bằng tay.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các đa tạp phức, các ánh xạ phủ, nửa mặt phẳng trên và nhóm modula. Nó không có định lý Riemann-Roch. Nhiều định nghĩa và định lý của cuốn sách này được gắn với tên của chúng trong Mathlib, và mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và sách kinh điển. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng dài hoặc cần công cụ của các cuốn sách sau. Ví dụ là định lý Radó rằng mỗi mặt Riemann có một cơ sở đếm được, định lý triệt tiêu Riemann và định lý Chow về các tập giải tích trong không gian xạ ảnh. Văn bản đánh dấu từng định lý đó, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ. Phần lớn các chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng: G2 Hình học cổ điển, G3 Đường cong và mặt, N7 Giải tích hàm, A5 Lý thuyết Galois, F6 Lý thuyết phạm trù hoặc T4 Đường cong eliptic. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy tính trước khi đọc một định lý. Năm mặt trở lại trong mọi chương, và mỗi đối tượng mới được tính trên chúng trước tiên.

- Mặt cầu Riemann $\mathbb{P}^1$, với hai bản đồ $z$ và $1/z$. Nó có giống 0, và các hàm phân hình của nó là các hàm hữu tỉ.
- Hình xuyến $\mathbb{C}/\Lambda$ của một dàn $\Lambda$. Nó có giống 1, vi phân chỉnh hình của nó là $dz$, và các hàm của nó là các hàm eliptic của N5.
- Mặt của $y^2 = x^5 - 1$, với hai lá trên mặt phẳng $x$. Nó có giống 2, các vi phân chỉnh hình của nó là $dx/y$ và $x \, dx/y$, và các hàm chỉ có cực điểm tại $\infty$ là các đa thức theo $x$ và $y$.
- Đường bậc bốn Klein $x^3 y + y^3 z + z^3 x = 0$ trong mặt phẳng xạ ảnh. Nó có giống 3, 168 tự đẳng cấu và 24 điểm Weierstrass, và 24 thất giác của mặt phẳng hyperbolic lát kín nó.
- Các đường cong Fermat $x^d + y^d = z^d$. Đường cong bậc $d$ có giống $(d - 1)(d - 2)/2$, nên $d = 3$ cho một hình xuyến và $d = 4$ cho một mặt giống 3.

Mỗi chương tính đối tượng của nó trên năm mặt này, từ giống trong Chương 2 đến phép lát bằng thất giác trong Chương 10. Các đáp số đều ngắn. Trên $y^2 = x^5 - 1$, không gian $L(n\infty)$ có cơ sở gồm các $x^i y^j$ với $j \leq 1$ và $2i + 5j \leq n$, nên $l(3\infty) = 2$, và các cấp cực 1 và 3 tại $\infty$ bị thiếu. Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong năm mặt. Rồi hãy hỏi chứng minh tổng quát phải làm gì mà ví dụ không cho thấy. Văn bản cũng làm như vậy.

Hãy vẽ các lá. Phần lớn các mặt của cuốn sách này phủ mặt cầu một vài lần, với các điểm phân nhánh ở chỗ các lá gặp nhau. Hãy vẽ các giá trị rẽ nhánh trong mặt phẳng, các vết cắt giữa chúng và các lá trên các vết cắt. Hãy đi theo một vòng nhỏ quanh mỗi giá trị rẽ nhánh, và ghi lại cách nó hoán vị các lá. Các hoán vị này cho giống, các chu kỳ và cơ sở đồng điều chính tắc.

Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Chương trình của Chương 8 tìm lại hệ thức $y^2 = x^5 - 1$ từ mười đơn thức $x^i y^j$ có cấp cực nhiều nhất là 10 tại $\infty$, mười đơn thức nằm trong một không gian số chiều 9. Chương trình của Chương 10 tìm ra rằng $X_0(N)$ có giống 0 khi $N = 1$ đến 10, 12, 13, 16, 18 và 25, và giống 1 khi $N = 11$.

## Ký hiệu

Các ký hiệu $X$ và $Y$ chỉ các mặt Riemann, theo định nghĩa là liên thông, và $g(X)$, hay $g$, là giống của một mặt compact. Ký hiệu $\mathbb{P}^1$ chỉ mặt cầu Riemann, mà N5 viết là $\hat{\mathbb{C}}$, còn $\mathbb{P}^n$ là không gian xạ ảnh phức. Ký hiệu $\mathbb{C}/\Lambda$ chỉ hình xuyến của một dàn $\Lambda$. Ký hiệu $\mathbb{D}$ chỉ đĩa đơn vị và $H$ là nửa mặt phẳng trên $\operatorname{Im} z > 0$. G4 viết $\mathbb{H}^n$ cho một nửa không gian đóng, ký hiệu mà cuốn sách này không dùng. Với một hàm phân hình $f$ và một điểm $p$, ký hiệu $\operatorname{ord}_p f$ chỉ cấp của $f$ tại $p$, và $e_p$ là bội của một ánh xạ chỉnh hình tại $p$. Các ký hiệu $\partial$ và $\bar\partial$ chỉ các phần kiểu $(1, 0)$ và $(0, 1)$ của đạo hàm ngoài $d$, và $\star$ là toán tử sao trên các 1-dạng. Ký hiệu $\operatorname{Res}_p \omega$ chỉ thặng dư của một vi phân phân hình $\omega$ tại $p$. N5 viết $\operatorname{Res}(f, a)$ cho thặng dư của một hàm, mà ở đây là $\operatorname{Res}_a f(z) \, dz$.

Ký hiệu $\operatorname{div} f$ chỉ ước của một hàm hay một vi phân, $\deg D$ là bậc của một ước $D$, và $D \geq 0$ nói rằng $D$ không có hệ số âm. Ký hiệu $L(D)$ chỉ không gian các hàm phân hình $f$ với $\operatorname{div} f + D \geq 0$, và $l(D)$ là số chiều của nó. Ký hiệu $K$ chỉ một ước chính tắc, tức ước của một vi phân phân hình. Ký hiệu $|D|$ chỉ hệ tuyến tính đầy đủ của $D$ và $\varphi_D$ là ánh xạ của nó vào không gian xạ ảnh. Ký hiệu $O(D)$ chỉ phân thớ đường của $D$. Ký hiệu $H^1(D)$ chỉ không gian các đuôi Laurent modulo các hàm toàn cục của Mục 6.3, và $h^1(D)$ là số chiều của nó. Ký hiệu $\operatorname{Jac} X$ chỉ đa tạp Jacobi của $X$, $A$ là ánh xạ Abel-Jacobi, $\operatorname{Sym}^g X$ là lũy thừa đối xứng, và $\theta(z, Z)$ là hàm theta Riemann của một ma trận chu kỳ $Z$. Khi giống bằng 1, đó là hàm theta của N5. Ký hiệu $\operatorname{PSL}(2, \mathbb{R})$ chỉ nhóm các ánh xạ Möbius của $H$, $\Gamma_0(N)$ và $\Gamma(N)$ là các nhóm con đồng dư của $\operatorname{PSL}(2, \mathbb{Z})$, $X_0(N)$ là đường cong modula của $\Gamma_0(N)$, và $j$ là bất biến $j$. Một tham chiếu như “G5, Mục 11.6” chỉ đến một mục của G5. Một mệnh đề có đánh số của một cuốn sách trước được trích dẫn theo cùng cách, với tên cuốn sách đứng trước, như “N5, Định lý” và số của nó.

## Bốn phần

Phần I, các Chương 1 và 2, là về các mặt và các ánh xạ. Chương 1 định nghĩa mặt Riemann bằng các bản đồ, dựng năm mặt xuyên suốt, và chứng minh rằng một ánh xạ chỉnh hình có dạng địa phương $z \mapsto z^k$, nên một ánh xạ khác hằng giữa các mặt compact là toàn ánh. Chương 2 đếm bậc của một ánh xạ như vậy, chứng minh công thức Riemann-Hurwitz và tìm giống của mỗi mặt xuyên suốt. Chương này cũng chứng minh định lý tồn tại Riemann và cận $84(g - 1)$ của Hurwitz cho số các tự đẳng cấu.

Phần II, các Chương 3 đến 6, là về các dạng và định lý Riemann-Roch. Chương 3 nghiên cứu các vi phân chỉnh hình và phân hình, với các chu kỳ và thặng dư của chúng. Chương 4 chứng minh phân tích Hodge trên một mặt và suy ra từ đó rằng một mặt compact giống $g$ có $g$ vi phân chỉnh hình và nhiều hàm phân hình. Chương 5 định nghĩa các ước, các không gian $L(D)$ và các phân thớ đường, và ánh xạ một mặt vào không gian xạ ảnh bằng một hệ tuyến tính. Chương 6 chứng minh đối ngẫu Serre và định lý Riemann-Roch, và tìm các điểm Weierstrass.

Phần III, các Chương 7 và 8, là về đa tạp Jacobi và đường cong. Chương 7 dựng ma trận chu kỳ và đa tạp Jacobi, và chứng minh định lý Abel và phép nghịch đảo Jacobi, với hàm theta. Chương 8 nhúng mỗi mặt compact vào không gian xạ ảnh bằng một ước có bậc lớn, cho thấy ảnh là một đường cong đại số trơn, và cho các mặt compact tương ứng với các trường hàm phân hình của chúng.

Phần IV, các Chương 9 và 10, là về phép đơn trị hóa. Chương 9 chứng minh bằng phương pháp Perron rằng mỗi mặt Riemann đơn liên là $\mathbb{P}^1$, $\mathbb{C}$ hoặc $\mathbb{D}$, và tìm mọi mặt như một thương của một trong ba mặt đó. Chương 10 nghiên cứu các nhóm Fuchs qua các miền cơ bản của chúng, chứng minh định lý đa giác Poincaré cho các đa giác compact, và tính giống của các đường cong modula.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và phần lớn các lộ trình sau phần lõi dẫn đến một cuốn sách sau. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng.

- Phần lõi, cho mọi bạn đọc: các Chương 1 đến 6.
- Lộ trình đến cột mốc và hệ quả của nó: phần lõi, rồi các Chương 7 và 8. Bạn đọc chỉ muốn học các đường cong có thể đọc các Mục 8.1 đến 8.6 sau phần lõi.
- Lộ trình đến G15 Hình học phức: các Chương 1 đến 8.
- Lộ trình đến G31 Đa tạp hyperbolic chiều 3: các Chương 1 đến 5, các Mục 6.1 đến 6.5, và các Chương 9 và 10.
- Lộ trình đến T7 Dạng modula: phần lõi, rồi các Chương 9 và 10.
- Một khóa học một học kỳ: phần lõi và các Mục 8.1 đến 8.4, với Chương 9 là một đề tài.
