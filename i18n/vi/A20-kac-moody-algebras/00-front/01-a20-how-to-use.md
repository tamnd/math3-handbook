---
title: "Cách dùng cuốn sách này"
source: content/A20-kac-moody-algebras/00-front/01-a20-how-to-use.md
source_hash: "bb1d909a"
translator: agent
reviewed_by: ""
---

Hãy lấy ma trận $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$. Nó có các số $2$ trên đường chéo và các số nguyên không dương ngoài đường chéo, như một ma trận Cartan của A9. Nhưng định thức của nó là $0$, và vectơ $(1, 1)$ thuộc hạt nhân của nó, nên nó không có trong danh sách nào của A9. Năm 1968, Kac và Moody, mỗi người một cách độc lập, nhận ra rằng các hệ thức Serre có nghĩa với mọi ma trận loại này. Với ma trận trên, chúng cho một đại số vô hạn chiều. Đại số này được dựng từ các vòng $\mathfrak{sl}_2 \otimes \mathbb{C}[t, t^{-1}]$, thêm một phần tử tâm và một phép suy dẫn. Các nghiệm của nó không cùng một loại: một số nghiệm có độ dài $0$. Các đặc trưng của nó là các tổng vô hạn, và công thức Weyl cho đặc trưng, khi được mở rộng, cho tích ba Jacobi. Cuốn sách này dựng các đại số ấy, tìm các nghiệm và các môđun của chúng, và chứng minh công thức đặc trưng của Weyl và Kac. @fig:a20-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:a20-chapter-graph {fig=a20-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên rút gọn. Mỗi hộp ghi tên phần của nó, và các hộp của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó.
:::

## Vì sao nên đọc

A9 kết thúc với danh sách các đại số Lie nửa đơn trên $\mathbb{C}$ và các công thức Weyl cho môđun của chúng. Mỗi đại số đến từ ma trận Cartan của nó, và ma trận này xác định dương sau một phép co giãn. Cuốn sách này bỏ điều kiện cuối cùng ấy. Một ma trận Cartan suy rộng có các số $2$ trên đường chéo, các số nguyên không dương ngoài đường chéo, và các phần tử bằng không của nó nằm ở những vị trí đối xứng nhau. Mỗi ma trận như vậy cho một đại số Lie, đại số Kac-Moody của nó.

Các ma trận chia thành ba kiểu (@sec:gcmx-trichotomy). Các ma trận kiểu hữu hạn cho lại các đại số của A9. Các ma trận kiểu afin cho các đại số afin, là mở rộng tâm của các đại số gồm những vòng trong một đại số Lie đơn. Các đại số này có một lý thuyết môđun phong phú. Với các thừa số thích hợp, các đặc trưng của mỗi mức sinh ra một không gian mà $\mathrm{SL}_2(\mathbb{Z})$ biến thành chính nó (Chương 10). Các đồng nhất thức mẫu thức của các đại số này là các đồng nhất thức của Euler, Jacobi và Macdonald. Các ma trận kiểu bất định cho những đại số mà bội của các nghiệm, trong trường hợp tổng quát, chưa có công thức đơn giản nào được biết (theo những gì chúng tôi biết vào ngày 29 tháng 12 năm 2026). Trong số đó có các đại số hyperbolic, chẳng hạn đại số của $E_{10}$.

Khi học xong cuốn sách, bạn có thể:

- quyết định một ma trận Cartan suy rộng có kiểu hữu hạn, kiểu afin hay kiểu bất định, và gọi tên sơ đồ của nó trong hai trường hợp đầu;
- dựng đại số của một ma trận, và tìm tâm, các iđêan và bội của các nghiệm có chiều cao nhỏ;
- tìm dạng bất biến và toán tử Casimir của một đại số đối xứng hóa được;
- liệt kê các nghiệm thực và các nghiệm ảo của một đại số afin, và viết một nhóm Weyl afin thành một tích nửa trực tiếp;
- chuyển qua lại giữa một đại số afin và một đại số vòng, và giải thích vì sao mở rộng tâm là duy nhất;
- quyết định một môđun trọng cao nhất có khả tích hay không, và liệt kê các trọng của nó;
- chứng minh công thức Weyl-Kac, và tính bội của các nghiệm và bội của các trọng từ công thức đó;
- chứng minh tích ba Jacobi, định lý số ngũ giác Euler và các đồng nhất thức Macdonald từ một đồng nhất thức mẫu thức;
- dựng đại số Virasoro từ các dòng, và tính các điện tích trung tâm;
- biến đổi các đặc trưng dưới phép $\tau \mapsto -1/\tau$, và kiểm tra một bảng của ma trận $S$;
- dựng biểu diễn cơ bản của một đại số afin kiểu A, D hoặc E bằng các toán tử đỉnh;
- nói được giả thuyết moonshine khẳng định điều gì, và một đại số Lie có các nghiệm đơn ảo tham gia vào chứng minh của giả thuyết đó như thế nào.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học đã học xong A9 Đại số Lie. Bạn cần phân tích không gian nghiệm, hệ nghiệm cùng các cơ sở của nó, nhóm Weyl và phép trình bày của nó, và các sơ đồ Dynkin cùng phân loại của chúng. Bạn cần định lý Poincaré, Birkhoff và Witt, các môđun Verma, định lý về trọng cao nhất và công thức đặc trưng Weyl. A9 chứng minh mọi kết quả này, trừ định lý Serre và tính liên hợp của các đại số con Cartan. Không chứng minh nào trong cuốn sách này dùng một trong hai định lý đó.

Từ A2 Đại số tuyến tính nâng cao bạn cần định lý Perron và Frobenius về các ma trận không âm, trong Chương 13, và các dạng song tuyến tính đối xứng cùng ký số của chúng, trong Chương 10. Chương 1 của cuốn sách này quyết định kiểu của một ma trận bằng nghiệm Perron của một ma trận không âm. Từ A3 Nhóm bạn cần tích nửa trực tiếp, trong Chương 7, và phép trình bày nhóm, trong Chương 11. Các nhóm Weyl afin của chương thứ tư là các tích nửa trực tiếp. Từ A6 Môđun bạn cần đại số tensor và đại số đối xứng, trong Chương 8, và bổ đề Schur, trong Chương 10.

Bao đóng của cuốn sách này cũng chứa A1, A4, F1, N1 và các cuốn sách phổ thông trừ S22. Cuốn sách không giả định bạn đã biết dạng modula, giải tích phức, phân hoạch hay đại số đỉnh. Chương về các hàm theta phát biểu ba sự kiện của giải tích kèm nguồn của chúng, và không dùng gì khác từ giải tích. Hãy làm bài kiểm tra @sec:a20-are-you-ready trước. Bài kiểm tra mất khoảng một giờ. Mỗi đáp án nêu tên mục của A9, A2, A3 hoặc A6 dạy kỹ năng đó.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một mục mở đầu với một câu hỏi và một phép tính nhỏ trên một trong các ví dụ của kho dưới đây.
2. Mục tiêu và kiến thức cần có.
3. Các mục, nhiều nhất là chín. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Trước một chứng minh dài, văn bản nêu kế hoạch của nó trong bốn dòng.
4. “Tự kiểm tra” ở cuối mỗi mục: ba câu hỏi ngắn, với đáp án ở cuối chương.
5. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu, và các sách khác.
6. Một bản tóm tắt, với một bảng các ký hiệu của chương.
7. Mười sáu bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục, và bốn sao (★★★★) là các bài khó hơn, mỗi bài lấy từ một nguồn mà lời giải nêu tên. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý tổng quát, hãy kiểm tra định lý trên ví dụ nhỏ nhất của kho. Sau khi đọc chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ các quy tắc sau.

- Mỗi ý tưởng mới bắt đầu bằng ví dụ nhỏ nhất. Mỗi chương làm xong trường hợp đại số afin của $\mathfrak{sl}_2$ trước khi phát biểu một định lý tổng quát.
- Mỗi con số mà một câu khẳng định đều nằm trong một bảng, và một chương trình của `examples/A20` tính bảng đó.
- Trước mỗi chứng minh dài, văn bản nêu kế hoạch của nó trong bốn dòng, và chứng minh đi theo kế hoạch đó.
- Một định lý mà cuốn sách phát biểu nhưng không chứng minh được đánh dấu “chỉ phát biểu”, kèm nguồn của nó. Tại chỗ đó văn bản nói rằng định lý không được chứng minh ở đây. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý chỉ được phát biểu, với hai ngoại lệ. Chương về các hàm theta dựa vào ba sự kiện giải tích của nó. Phác thảo chứng minh giả thuyết moonshine dựa vào định lý về môđun moonshine. Các chương cuối nói rõ điều này ở nơi chúng dùng đến.
- Từ “còn mở” luôn đi với một ngày. Một bài toán còn mở vào ngày đó theo các nguồn mà văn bản nêu tên. Văn bản không gọi một bài toán là còn mở nếu không có một ngày như vậy.

Cuốn sách phát biểu một số định lý kèm nguồn của chúng và không chứng minh chúng. Đó là định lý của Peterson và Kac về tính liên hợp, định lý của Kumar và Mathieu, định lý của Friedan, Qiu và Shenker, và định lý của Feigin và Frenkel. Các định lý của Lepowsky và Wilson, của Frenkel, Lepowsky và Meurman, của Borcherds, và của Khovanov, Lauda và Rouquier cũng chỉ được phát biểu, và công thức Verlinde cũng vậy.

Bạn có thể kiểm tra một số con số của chương thứ nhất ngay bây giờ. Ma trận $E_{10}$ có định thức $-1$ (@prop:gcmx-e10). Sơ đồ afin $E_8^{(1)}$ có các nhãn $a_0, \dots, a_8$ bằng $1, 2, 3, 4, 6, 5, 4, 3, 2$, với tổng $30$. Với $F_4^{(1)}$ tổng các nhãn và tổng các đối nhãn là $12$ và $9$, và với $G_2^{(1)}$ chúng là $6$ và $4$ (@sec:gcmx-marks). Có $238$ sơ đồ hyperbolic, với hạng từ $3$ đến $10$ (@sec:gcmx-hyperbolic).

## Kho ví dụ

Các ví dụ như nhau xuất hiện suốt cuốn sách.

- Bốn ma trận cỡ $2$ trong mục mở đầu của Chương 1: $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ kiểu hữu hạn, $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ và $\begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}$ kiểu afin, và $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$ kiểu bất định (@sec:gcmx-opening).
- Các đại số afin của $\mathfrak{sl}_2$, của $\mathfrak{sl}_3$ và của đại số kiểu $E_8$. Đại số thứ nhất, viết là $\widehat{\mathfrak{sl}}_2$, xuất hiện đầu tiên trong mọi chương.
- Ma trận hyperbolic $E_{10}$ (@sec:gcmx-hyperbolic).

Ma trận $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$ là ma trận đối xứng nhỏ nhất cỡ $2$ mà đại số của nó có các nghiệm với bình phương độ dài âm. Bội của các nghiệm của nó trở lại trong chương về phần tử sinh và hệ thức và trong chương về công thức đặc trưng.

## Ký hiệu

Mọi đại số Lie đều trên $\mathbb{C}$, trừ khi một mục nói là $\mathbb{R}$. Một ma trận Cartan suy rộng là $A = (a_{ij})$ cỡ $n$, với $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$, như trong sách của Kac [@kac1990]. A9 dùng $c_{ij} = \langle \alpha_i, \alpha_j \rangle$. Vậy $A = C^T$ với ma trận Cartan $C$ của A9, và các kiểu $B$ và $C$ đổi chỗ cho nhau nếu bạn quên phép chuyển vị. Với $B_2$, trong đó $\alpha_2$ là nghiệm ngắn, A9 có $C = \begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix}$, và cuốn sách này có $A = \begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}$ (@sec:gcmx-matrices). Mũi tên của một sơ đồ chỉ đến nghiệm ngắn hơn, như trong A9.

$\mathfrak{h}$ là đại số con Cartan và $\mathfrak{h}^*$ là đối ngẫu của nó. $\alpha_i$ là các nghiệm đơn và $\alpha_i^\vee$ là các đối nghiệm đơn. $e_i$ và $f_i$ là các phần tử sinh Chevalley. $Q$ là dàn nghiệm, và $Q_+$ là tập các tổng của các nghiệm đơn với hệ số trong $\mathbb{N}$. $\mathfrak{g}(A)$ là đại số Kac-Moody, $\mathfrak{g}'(A)$ là đại số dẫn xuất của nó, và $\mathfrak{n}_+$, $\mathfrak{n}_-$ là phần dương và phần âm của nó. $\Delta$ là tập các nghiệm của $\mathfrak{g}(A)$, với các nghiệm dương $\Delta_+$, các nghiệm thực $\Delta^{\mathrm{re}}$ và các nghiệm ảo $\Delta^{\mathrm{im}}$. Chữ $\Phi$ vẫn dành cho một hệ nghiệm hữu hạn, và $\operatorname{mult} \alpha$ là số chiều của $\mathfrak{g}_\alpha$.

$(x \mid y)$ là dạng bất biến, $\Omega$ là toán tử Casimir, và $\rho$ là một phần tử của $\mathfrak{h}^*$ với $\langle \rho, \alpha_i^\vee \rangle = 1$ với mọi $i$. $W$ là nhóm Weyl, $\ell(w)$ là độ dài và $\varepsilon(w) = (-1)^{\ell(w)}$ là dấu. Một dấu chấm đánh dấu đối tượng hữu hạn nằm dưới một đại số afin: $\dot{\mathfrak{g}}$, $\dot{\mathfrak{h}}$, $\dot\rho$ và $\dot W$, với nghiệm cao nhất $\theta$ và hạng $\ell$. $\delta$ là nghiệm ảo cơ sở của một đại số afin và không bao giờ là vectơ Weyl. $a_i$ và $a_i^\vee$ là các nhãn và các đối nhãn, và $h$ và $h^\vee$ là số Coxeter và số Coxeter đối ngẫu. Một phần tử của $\mathfrak{h}$ cũng là $h$, và văn bản nói rõ là nghĩa nào. $K$ là phần tử tâm chính tắc, $d$ là phần tử co giãn và $k$ là mức.

$\Lambda$, $\lambda$ và $\mu$ là các trọng, và $\Lambda_i$ là các trọng cơ bản. $P$ là tập các trọng nguyên và $P_+$ là tập các trọng nguyên trội. $M(\Lambda)$ là môđun Verma và $L(\Lambda)$ là thương bất khả quy của nó, như trong A9. $\operatorname{ch} V$ là đặc trưng hình thức, và $e^\lambda$ là một hàm mũ hình thức. $\varphi(q)$ là tích của các thừa số $1 - q^n$ với $n \ge 1$, và $\eta(\tau) = q^{1/24} \varphi(q)$ với $q = e^{2\pi i \tau}$. $\mathrm{Vir}$ là đại số Virasoro, với cơ sở $L_n$, phần tử tâm $C$ và điện tích trung tâm $c$.

Các nghiệm đơn của một đại số afin là $\alpha_0, \dots, \alpha_\ell$. Trong kiểu $A_{2\ell}^{(2)}$ cách đánh số là của Kac, với $a_0 = 2$. Đại số afin của $\dot{\mathfrak{g}}$ là $\mathbb{C}[t, t^{-1}] \otimes \dot{\mathfrak{g}} \oplus \mathbb{C}K \oplus \mathbb{C}d$, có $d$. Văn bản viết “có $d$” và “không có $d$” ở nơi sự khác nhau là quan trọng. Một tham chiếu như “A9, Định lý 9.4” chỉ đến một kết quả của A9.

## Bốn phần

Phần I, gồm các Chương 1 đến 4, đi từ một ma trận đến một đại số. Chương 1 xếp các ma trận Cartan suy rộng vào ba kiểu và liệt kê các sơ đồ kiểu hữu hạn và kiểu afin. Chương 2 dựng đại số Kac-Moody của một ma trận bằng phần tử sinh và hệ thức, và chỉ ra rằng các hệ thức Serre đúng trong nó. Chương 3 dựng dạng bất biến của một đại số đối xứng hóa được và toán tử Casimir của nó. Chương 4 dựng nhóm Weyl, nón Tits, các nghiệm thực và các nghiệm ảo, và tìm các nghiệm và nhóm Weyl của một đại số afin.

Phần II, gồm Chương 5 và 6, bàn về các đại số afin và môđun của chúng. Chương 5 thể hiện mỗi đại số afin không xoắn dưới dạng một mở rộng tâm của một đại số vòng, và chỉ ra rằng mở rộng đó là duy nhất. Chương 6 dựng các môđun trọng cao nhất khả tích, tìm các trọng của chúng, và chứng minh tính hoàn toàn khả quy và tính unita.

Phần III, gồm các Chương 7 đến 10, bàn về đặc trưng và đồng nhất thức. Chương 7 chứng minh công thức đặc trưng Weyl-Kac, cột mốc của cuốn sách, và chỉ ra rằng các hệ thức Serre là đủ. Chương 8 chứng minh các đồng nhất thức Macdonald, với tích ba Jacobi và định lý số ngũ giác Euler là các trường hợp nhỏ nhất. Chương 9 dựng đại số Virasoro và cách dựng Sugawara, và tính các điện tích trung tâm. Chương 10 biến các đặc trưng thành các hàm trên nửa mặt phẳng trên và xác định chúng thay đổi như thế nào dưới phép $\tau \mapsto -1/\tau$.

Phần IV, gồm Chương 11 và 12, bàn về toán tử đỉnh và moonshine. Chương 11 dựng biểu diễn cơ bản của một đại số afin kiểu A, D hoặc E bằng các toán tử đỉnh, đó là định lý của Frenkel, Kac và Segal. Chương 12 là một chương tổng quan. Nó bàn về các đại số Lie của Borcherds có nghiệm đơn ảo và công thức mẫu thức của chúng, và phác thảo cách Borcherds chứng minh giả thuyết moonshine.

## Chương trình và Lean

Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/A20` của mã nguồn cuốn sách, kèm các phép kiểm thử để kiểm tra nó. Gói của Chương 1 là `examples/A20/cartan`. Nó quyết định kiểu của một ma trận, tính các nhãn và các đối nhãn, và đếm các ma trận hyperbolic cỡ $3$. Các gói tính toán với số nguyên và phân số chính xác. Một chương trình tìm ra một trường hợp sai chứ không chứng minh một khẳng định, nên văn bản chứng minh mỗi khẳng định và dùng chương trình để kiểm tra.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc Lean. Thư viện của bộ sách dự định có một module cho mỗi chương của cuốn sách này. Trong phiên bản mà chúng tôi dùng, Mathlib có các ma trận Cartan kiểu hữu hạn với `Matrix.IsFiniteCartan`. Nó có đại số Lie của một ma trận theo các hệ thức Serre với `Matrix.ToLieAlgebra`, các đại số vòng và định lý số ngũ giác. Nó không có vị từ nào cho các ma trận Cartan suy rộng của mọi kiểu và không có công thức Weyl-Kac.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Chương trình của @fig:a20-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi mục mà các mục của nó dùng. Mỗi lộ trình cũng chứa mục mở đầu của mỗi chương mà nó đi vào, và mục này không chứng minh gì mà một mục sau dùng đến.

- Lộ trình ngắn nhất tới cột mốc: các Mục 1.2 đến 1.4, 2.2 đến 2.6, 3.2 đến 3.4, 3.6 và 3.7. Rồi các Mục 4.2 đến 4.4, 6.2 đến 6.5 và 7.2 đến 7.5. Lộ trình này cho công thức Weyl-Kac với mọi ma trận đối xứng hóa được.
- Lộ trình tới các đồng nhất thức: lộ trình ngắn nhất, rồi các Mục 1.5 đến 1.7, 3.5, 4.5 đến 4.8, 5.2 đến 5.6 và 8.2 đến 8.5.
- Các hệ thức Serre là đủ: các Mục 1.2 đến 1.5, 2.2 đến 2.6, 3.2 đến 3.4, 3.6, 3.7, 4.2, 4.5, 4.6, 6.2 và 7.6.
- Các đại số afin: các Mục 1.2 đến 1.7, 2.2 đến 2.6, 3.2 đến 3.6, 4.2 đến 4.8 và Chương 5.
- Lý thuyết số: lộ trình tới các đồng nhất thức, rồi các Mục 5.7, 6.6, 7.8, 8.6, 8.7, 9.2, 9.5 và 9.6, và Chương 10.
- Vật lý toán: lộ trình tới các đồng nhất thức, rồi Chương 6, Mục 8.6, và các Chương 9 và 11. Trong lần đọc đầu, bạn có thể chấp nhận công thức của Mục 7.4 như một kết quả chỉ phát biểu và bỏ qua chứng minh của nó.
- Moonshine: lộ trình tới các đồng nhất thức, rồi các Mục 11.2 đến 11.5 và Chương 12. Để đọc riêng Chương 12, bạn chỉ cần các Mục 1.2, 1.3, 2.2 đến 2.4, 3.2 và 3.3.
- Một khóa học một học kỳ: các Chương 1 đến 7 trừ các Mục 1.8, 2.8, 4.9, 5.7, 6.8 và 7.8, rồi các Mục 8.2 đến 8.6.
