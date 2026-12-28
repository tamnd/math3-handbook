---
title: "Cách dùng cuốn sách này"
source: content/G14-cohomology-of-schemes/00-front/01-g14-how-to-use.md
source_hash: "97adecdf"
translator: agent
reviewed_by: ""
---

Ánh xạ $(s : t) \mapsto (s^4 : s^3 t : s t^3 : t^4)$ đặt đường thẳng xạ ảnh vào $\mathbb{P}^3$ thành một đường cong $C$ bậc 4. Một dạng tuyến tính của $\mathbb{P}^3$ trở thành một dạng bậc 4 theo $s$ và $t$ trên $C$. Có năm đơn thức bậc 4, và các dạng tuyến tính cho bốn đơn thức trong số đó. Dạng $s^2 t^2$ bị thiếu. Dạng này là một lát cắt hoàn toàn hợp lệ của $\mathcal{O}(1)$ trên đường cong, nhưng không dạng tuyến tính nào của không gian có hạn chế bằng nó. Bây giờ hãy thử các dạng bậc hai. Chúng cho cả chín đơn thức bậc 8 theo $s$ và $t$, và một hệ thức là $x_0 x_3 = x_1 x_2$. Vậy khoảng hở khép lại ở bậc 2.

Một chiều bị thiếu đó đo điều gì? Gọi $\mathcal{I}$ là bó các hàm trên $\mathbb{P}^3$ bằng không trên $C$. Dãy $0 \to \mathcal{I}(1) \to \mathcal{O}(1) \to \mathcal{O}_C(1) \to 0$ là một dãy khớp các bó, nhưng trên các lát cắt toàn cục, ánh xạ cuối không phải là toàn ánh. Đại số đồng điều nối tiếp dãy này bằng một nhóm mới:
$$ 0 \to k^4 \to k^5 \to H^1(\mathbb{P}^3, \mathcal{I}(1)) \to 0 . $$
Ánh xạ thứ nhất gửi các dạng tuyến tính đến các lát cắt trên $C$, và nhóm mới có số chiều 1. Nhóm đó là đối đồng điều của bó $\mathcal{I}(1)$. Nó giữ lại những gì bị mất giữa một bó và các lát cắt của bó đó. Bạn có thể tính nhóm này, và khi đó bạn biết khoảng hở trước khi đi tìm nó.

Đây là trường hợp thứ hai. Cho $C$ là một đường cong phẳng trơn bậc 4. Bảng dưới đây ghi số chiều $h^0$ của không gian các lát cắt của $\mathcal{O}_C(m)$ và số chiều $h^1$ của nhóm mới.

| $m$ | $-1$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}_C(m))$ | 0 | 1 | 3 | 6 |
| $h^1(\mathcal{O}_C(m))$ | 6 | 3 | 1 | 0 |

Hãy đọc hàng thứ hai từ phải sang trái, bạn sẽ được hàng thứ nhất. Đây không phải là sự tình cờ. Hai không gian $H^1(C, \mathcal{O}_C(m))$ và $H^0(C, \mathcal{O}_C(1 - m))$ đối ngẫu với nhau. Quy tắc này đúng trên mọi đường cong xạ ảnh trơn, với bó các vi phân thay cho $\mathcal{O}_C(1)$. Đó là đối ngẫu Serre. Cột mốc của cuốn sách là dạng của đối ngẫu này cho một lược đồ xạ ảnh Cohen-Macaulay có mọi thành phần cùng số chiều. Các định lý Riemann-Roch cho đường cong và cho mặt là những ứng dụng đầu tiên của định lý đó. @fig:g14-chapter-graph cho thấy con đường đi đến cột mốc và những gì tiếp theo sau.

::: figure fig:g14-chapter-graph {fig=g14-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương từ 1 đến 7, được tô nền, có những mục nằm trên lộ trình ngắn nhất đến cột mốc. Một mũi tên từ một chương đến một chương khác cho biết chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên đến nó. Chỉ những mũi tên không được cho bởi một đường đi khác theo các mũi tên mới được vẽ. Thường thì chỉ cần vài mục của chương đứng trước. Chẳng hạn, Chương 9 chỉ dùng Mục 6.2 của Chương 6 và Mục 7.2 của Chương 7.
:::

## Vì sao nên đọc

G13 Lược đồ đã nhiều lần dừng lại ở cùng một câu hỏi: một lát cắt của bó thương có đến từ một lát cắt của bó ban đầu hay không? Cuốn sách này trả lời câu hỏi đó bằng các con số. Bạn viết một dãy khớp, tính một nhóm trên không gian xạ ảnh, và đọc ra câu trả lời.

Phương pháp này đủ mạnh cho cả những câu hỏi không nhắc đến bó. Lấy một đường cong xạ ảnh trơn giống $g$ trên một trường có $q$ phần tử, sao cho đường cong vẫn liên thông trên mỗi trường lớn hơn. Đường cong đó có thể có bao nhiêu điểm với tọa độ thuộc trường này? Câu trả lời là nhiều nhất $q + 1 + 2g\sqrt{q}$, và chứng minh trong Mục 7.8 là một phép tính với các đường cong trên một mặt. Vậy một đường cong như thế với giống 1 trên $\mathbb{F}_5$ có nhiều nhất 10 điểm. Có bao nhiêu đường thẳng nằm trên một mặt bậc ba trơn trên một trường đóng đại số? G7 Đa tạp đại số đếm được 27 bằng một lập luận dài, còn Chương 13 tìm ra số này từ một công thức cho các không điểm của một lát cắt.

Các nhóm này cũng mô tả các họ. Khi một phương trình phụ thuộc vào một tham số, số chiều có thể nhảy tại các giá trị đặc biệt, và Chương 8 cho biết nó nhảy theo hướng nào. Cũng chính các nhóm này là không gian tiếp xúc của những không gian có các điểm là các đường cong hay các phân thớ.

Cũng có hai lời cảnh báo. Hai mặt phẳng trong $\mathbb{P}^4$ gặp nhau tại một điểm không có đối ngẫu như trong bảng, nên từ Cohen-Macaulay trong phát biểu của cột mốc là cần thiết. Trong đặc số $p$, một dạng đóng có thể không có nguyên hàm vì một lý do không liên quan gì đến các vòng kín. Các Chương 10 và 11 nghiên cứu khiếm khuyết này, rồi dùng nó để chứng minh một định lý trong đặc số 0.

Khi học xong cuốn sách, bạn có thể:

- viết dãy khớp ứng với một câu hỏi về lát cắt, và nêu tên nhóm quyết định câu hỏi đó;
- tính đối đồng điều của một bó từ một phủ afin gồm hai hoặc ba mảnh;
- dùng các nhóm $H^1$ để nói khi nào một lược đồ là afin;
- viết bảng các nhóm $H^i(\mathbb{P}^n, \mathcal{O}(m))$, và từ đó tìm bảng của một giao đầy đủ;
- phân rã một phân thớ vectơ trên đường thẳng xạ ảnh;
- nói một phép xoắn phải lớn đến mức nào thì một khoảng hở khép lại;
- dùng đối ngẫu Serre, và nói vì sao đối ngẫu này cần từ Cohen-Macaulay;
- tính giống của một đường cong kỳ dị, của một đường cong phủ một đường cong khác và của một đường cong trên một mặt;
- nhúng các đường cong có giống nhỏ, và tìm phương trình của chúng;
- nhân các đường cong trên một mặt, nổ một điểm, và chứng minh cận cho số điểm trên một trường hữu hạn;
- nói đối đồng điều thay đổi thế nào trong một họ, và tính không gian tiếp xúc của các bài toán moduli;
- tìm giới hạn của một họ các lược đồ con, và kiểm tra tính phẳng bằng các đa thức Hilbert;
- tính đối đồng điều của các dạng vi phân đại số;
- tính toán trong các vành Chow, và dùng chúng để đếm các đường thẳng trên một mặt bậc ba.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học, và cho người lớn tự học. Bạn đã biết lược đồ, bó tựa mạch lạc và vi phân, và bạn đã biết hàm tử dẫn xuất và dãy phổ. Bạn chưa từng dùng một nhóm đối đồng điều của một bó trên một lược đồ.

Bạn cần các phần sau của những cuốn trước.

- Từ G13 Lược đồ: các Chương từ 1 đến 11, tức lộ trình đến cuốn sách này mà G13 nêu ra. Hãy đọc cả các Mục 12.4 về đa tạp Grassmann, 12.5 về không gian tiếp xúc và 12.7 về các họ xem như hàm tử. Những chương bạn sẽ mở ra thường xuyên nhất là Chương 8 về bó tựa mạch lạc, Chương 9 về phân thớ đường, Chương 10 về vi phân và Chương 11 về cấu xạ phẳng.
- Từ A10 Đại số đồng điều: các Mục 1.2, 1.3, 1.6, 1.8, 2.4 và 2.7 về phức, nón và giới hạn, và các Mục từ 3.3 đến 3.5 về giải thức và vật nội xạ. Phần chính là các Mục từ 4.2 đến 4.8 về hàm tử dẫn xuất và đối đồng điều của bó, và từ 5.2 đến 5.6 về Tor, Ext và phức Koszul. Hãy đọc cả các Mục 5.8 và 5.9 về các syzygy và công thức Künneth, từ 8.2 đến 8.5 về dãy phổ, và 10.2, 10.3 và 10.7 về những ứng dụng đầu tiên của dãy phổ. Các Mục từ 9.2 đến 9.4 là về các phức kép, và Mục 12.2 là về phạm trù dẫn xuất.
- Từ A7 Đại số giao hoán: các Mục 3.6 về vành Artin, 4.4 về iđêan nguyên tố liên kết, 6.6 và từ 7.2 đến 7.6 về số chiều, và từ 8.2 đến 8.7 về đầy đủ hóa. Các Mục từ 9.2 đến 9.7 là về hàm Hilbert. Hãy đọc cả các Mục 10.3 và 10.4 về vành định giá rời rạc và miền Dedekind, từ 11.3 đến 11.8 về vành địa phương chính quy, và từ 12.2 đến 12.8 về tính phẳng. Các Mục 13.4 và 13.7 là về iđêan khởi đầu.
- Từ A6 Môđun: các Mục 7.2 về tiêu chuẩn Baer, 8.3 và 8.4 về lũy thừa ngoài và định thức, 9.3 và 9.4 về độ dài, và 12.3 về bổ đề Nakayama.
- Từ A5 Lý thuyết Galois: các Mục 1.5 về chuẩn của một mở rộng trường và 4.3 về các trường hoàn chỉnh.
- Từ G7 Đa tạp đại số: Mục 5.6 về định lý Bertini, và các Mục 7.2, 7.4 và 7.7 về số giao, định lý Bézout và bậc. Các Mục 8.3 và từ 8.6 đến 8.9 là về ước, định lý Riemann-Roch và các phủ của đường cong. Hãy đọc cả các Mục từ 9.4 đến 9.6 và 9.8 về phép nổ và giống của một đường cong kỳ dị, và các Mục 11.3, 11.4 và 11.6 về mặt bậc ba và các đường thẳng của nó.

Bó, thớ của bó và bó hóa nằm trong F6 Lý thuyết phạm trù, các Mục từ 12.3 đến 12.6. Các phần của G7 cần từ Chương 5 trở đi. Nếu bạn chỉ muốn học về lược đồ afin và đối đồng điều Čech, hoặc lý thuyết về các họ, bạn có thể bắt đầu mà không cần các phần đó.

Bao đóng của cuốn sách này cũng chứa A1 đến A5, F1, F3, G1, N1 và N3. Bạn không cần đa tạp trơn, tôpô đại số hay hình học phức. Hãy làm bài kiểm tra @sec:g14-are-you-ready trước. Bài mất khoảng 75 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời, về một đường thẳng, một đường cong hay một mặt với các số nhỏ.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Bạn thấy mỗi định lý lần đầu trên một trường hợp mà bạn có thể tính bằng tay. Một chứng minh dài bắt đầu bằng kế hoạch của nó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Chương trình. Các chương trình tính những bảng của văn bản, chẳng hạn các số chiều cho một giao đầy đủ hay số điểm của một đường cong. Chúng được viết bằng ngôn ngữ Go, nằm trong thư mục `examples/G14` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có lược đồ, bó môđun trên lược đồ, đối đồng điều của một bó như một hàm tử dẫn xuất, và bó nhão. Trong thư viện đó, ta không tìm thấy phép tính đối đồng điều của không gian xạ ảnh, không tìm thấy đối ngẫu Serre và không tìm thấy định lý Riemann-Roch. Vì vậy phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” đưa ra một phát biểu theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Cuốn sách phát biểu một số định lý không kèm chứng minh, vì chứng minh của chúng cần những công cụ mà cuốn sách không có. Các Mục 5.9, 10.6 và 13.5 chủ yếu nói về những định lý như vậy. Hai ví dụ là phép so sánh của Serre giữa bó đại số và bó giải tích, và định lý Grothendieck-Riemann-Roch. Văn bản đánh dấu từng định lý đó bằng cụm từ “chỉ phát biểu”, nêu nguồn của nó, và nói rằng ở đây không có chứng minh. Mọi kết quả có chứng minh đầy đủ đều không dựa vào định lý nào trong số đó.

Khi văn bản nói rằng một câu hỏi còn mở, nó ghi kèm một thời điểm. Một bản thảo chưa được người phản biện nào đọc thì được nêu kèm ngày của nó, và không chứng minh nào của cuốn sách dùng bản thảo đó.

## Cách đọc

Một mệnh đề có một nhóm $H^i$ thường che giấu một phép đếm đơn giản. Hãy đặt ba câu hỏi.

1. Dãy khớp nào là cơ sở của mệnh đề? Hãy viết dãy đó cùng các phép xoắn của nó. Sau đó đánh dấu các nhóm mà bạn biết là bằng không.
2. Mệnh đề nói gì trong trường hợp các bó $\mathcal{O}(m)$ trên $\mathbb{P}^1$? Ở đó mọi nhóm đều có một cơ sở gồm các đơn thức, nên bạn có thể kiểm tra từng bước bằng tay.
3. Giả thiết nào làm cho mệnh đề đúng? Các từ “hữu hạn”, “xạ ảnh”, “riêng” và “phẳng” có mặt trong một định lý vì chứng minh dùng đến chúng. Văn bản có một ví dụ cho thấy kết luận sai khi thiếu chúng.

Hãy giữ một bảng cho mỗi ví dụ mà bạn gặp, với một hàng cho mỗi $i$ và một cột cho mỗi phép xoắn. Nhiều chứng minh của cuốn sách này điền một bảng như vậy bắt đầu từ các góc của nó.

Một vài lược đồ trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Đường thẳng xạ ảnh và mặt phẳng xạ ảnh, nơi mọi nhóm của $\mathcal{O}(m)$ đều đã biết.
- Mặt phẳng bỏ đi gốc tọa độ. Nó không afin, và nhóm $H^1(\mathcal{O})$ của nó có số chiều vô hạn.
- Các đường cong phẳng, và các đường cong $y^2 = f(x)$, trơn hoặc có một điểm nút hay một điểm lùi.
- Đường bậc ba xoắn, không có khoảng hở nào, và đường cong bậc 4 ở đầu trang này, có một khoảng hở.
- Một đường cong eliptic, nơi một phân thớ đường bậc 0 có lát cắt khác 0 chỉ khi phân thớ đó tầm thường.
- Mặt bậc hai $\mathbb{P}^1 \times \mathbb{P}^1$, có các đường thẳng theo hai phương.
- Mặt phẳng được nổ tại một điểm. Nó có một đường cong tự gặp mình tại $-1$ điểm.
- Hai mặt phẳng trong $\mathbb{P}^4$ có một điểm chung, nơi tính đối ngẫu không còn đúng.

## Ký hiệu

Các chữ là những chữ của G13 và A10. Chữ $k$ chỉ một trường, và $A$ là một vành giao hoán. Văn bản nói rõ khi nào $k$ phải hoàn chỉnh hay đóng đại số, và khi nào $A$ phải là vành Noether. Các chữ $X$ và $Y$ chỉ các lược đồ, còn $S$ và $T$ chỉ các lược đồ cơ sở. Ký hiệu $X_s$ là thớ trên một điểm $s$, và $\kappa(x)$ là trường thặng dư tại $x$. Trong các Chương từ 3 đến 5, chữ $S$ còn là ký hiệu của vành phân bậc $A[x_0, \ldots, x_n]$, và khi đó văn bản nói rõ. Một đường cong là một lược đồ xạ ảnh trên một trường mà mọi thành phần đều có số chiều 1.

Các chữ $\mathcal{F}$ và $\mathcal{G}$ chỉ các bó môđun, $\mathcal{E}$ là bó tự do địa phương hạng hữu hạn với đối ngẫu $\mathcal{E}^\vee$, còn $\mathcal{L}$ và $\mathcal{M}$ là các bó khả nghịch. Phép xoắn là $\mathcal{F}(m) = \mathcal{F} \otimes \mathcal{O}(m)$. Như trong G13, các điểm của $\mathbb{P}(\mathcal{E})$ là các thương hạng 1 của $\mathcal{E}$.

Ký hiệu $H^i(X, \mathcal{F})$ là đối đồng điều của một bó, và $h^i(X, \mathcal{F})$ là số chiều của nó trên $k$. Văn bản chỉ viết $h^i$ khi số chiều này hữu hạn. Tổng đan dấu của các số này là đặc trưng Euler $\chi(X, \mathcal{F})$. Ký hiệu $\check{H}^i(\mathfrak{U}, \mathcal{F})$ là đối đồng điều Čech của một phủ $\mathfrak{U}$, và $R^i f_\ast \mathcal{F}$ là một ảnh trực tiếp bậc cao. Các nhóm $\operatorname{Ext}^i$ có một phiên bản bó là $\mathcal{E}xt^i$.

Ký hiệu $\Omega^p_{X/k}$ là bó các $p$-dạng. Khi $X$ trơn, $\omega_X$ là bó chính tắc của nó, và $K_X$ là một ước chính tắc. Ký hiệu $\omega_X^\circ$ là bó đối ngẫu hóa của một lược đồ xạ ảnh. Giống của một đường cong trơn là $g$, và giống số học của một đường cong là $p_a$. Với các ước trên một mặt, $D.E$ là số giao. Trong các Chương 12 và 13, trường là $K$, vì ở đó $k$ là số chiều của một chu trình. Một tham chiếu như “A7, Mục 1.5” chỉ đến một mục của A7.

## Bốn phần

Phần I, các Chương từ 1 đến 3, là phần tính toán. Chương 1 trình bày đối đồng điều của các bó môđun, và chứng minh rằng trên một không gian Noether, đối đồng điều này bằng không ở mọi bậc lớn hơn số chiều của không gian. Chương 2 chứng minh rằng một bó tựa mạch lạc trên một lược đồ afin không có đối đồng điều bậc dương. Vì vậy trên một lược đồ tách, một phủ afin là đủ để tính các nhóm của một bó như thế. Chương 3 làm điều này cho không gian xạ ảnh, và mọi phép tính về sau bắt đầu từ bảng của chương đó.

Phần II, các Chương 4 và 5, có hai định lý lớn. Trong Chương 4, các nhóm của một bó mạch lạc trên một lược đồ xạ ảnh có số chiều hữu hạn, và một phép xoắn đủ lớn làm mất các nhóm bậc dương. Chương 5 chứng minh đối ngẫu Serre và tìm ra những lược đồ nào có đối ngẫu này.

Phần III, các Chương từ 6 đến 9, dùng hai định lý đó. Chương 6 chứng minh định lý Riemann-Roch cho các đường cong trơn và cho các đường cong kỳ dị, và đi theo một đường cong vào không gian các vi phân của nó. Chương 7 nhân các đường cong trên một mặt. Chương này chứng minh định lý Riemann-Roch thứ hai và cận Weil. Chương 8 cho một lược đồ chuyển động trong một họ, và Chương 9 nghiên cứu đại lượng không được phép thay đổi, đó là đa thức Hilbert.

Phần IV, các Chương từ 10 đến 13, có hai chủ đề. Các Chương 10 và 11 dựng một đối đồng điều từ các dạng vi phân đại số, và dùng đặc số $p$ để chứng minh rằng một dãy phổ trong đặc số 0 dừng ở trang đầu tiên của nó. Các Chương 12 và 13 thay các số điểm bằng các lớp của chu trình. Trong ngôn ngữ này, các không điểm của một lát cắt của một phân thớ vectơ có một lớp, ngay cả khi số không điểm không hữu hạn.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong những mục của nó dùng, và chương trình của @fig:g14-chapter-graph kiểm tra điều này theo từng mục. Mọi mục đều có thể dùng các ký hiệu của Mục 1.2. Một số mục cũng nêu tên một kết quả ngoài lộ trình để so sánh. Không chứng minh nào cần đến kết quả đó. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của chương, và mục này ngắn, nên bạn hãy đọc cả mục đó.

- Cột mốc: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.4, 4.2 và từ 4.4 đến 4.6. Sau đó đọc các Mục từ 5.2 đến 5.7, 6.2, 6.3, 7.2 và 7.3.
- Lược đồ afin và đối đồng điều Čech: các Mục từ 1.2 đến 1.4, 1.7 và từ 2.2 đến 2.7.
- Đường cong: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.4, 4.2 và từ 4.4 đến 4.6. Sau đó đọc các Mục từ 5.2 đến 5.8 và từ 6.2 đến 6.7.
- Mặt và cận Weil: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.4, 4.2 và từ 4.4 đến 4.6. Sau đó đọc các Mục từ 5.2 đến 5.7, từ 6.2 đến 6.4 và từ 7.2 đến 7.8.
- Các họ: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.4, 3.7, 4.2, 4.3, 4.5, 4.6 và từ 8.2 đến 8.8.
- Biến dạng cấp một: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.7, 3.2, 3.4 và 8.6.
- Đa thức Hilbert và cận Mumford: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.5, 3.7 và từ 4.2 đến 4.7. Sau đó đọc các Mục 5.5, 6.2, 7.2, 8.2, 8.3 và từ 9.2 đến 9.7.
- Đối đồng điều de Rham đại số: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.5 và từ 4.2 đến 4.6. Đọc tiếp các Mục từ 5.2 đến 5.8 và 8.2. Sau đó đọc các Mục từ 10.2 đến 10.6 và từ 11.2 đến 11.4.
- Nhóm Chow: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.5, 3.7 và từ 4.2 đến 4.7. Sau đó đọc các Mục 5.5, 6.2, 7.2, 8.2, 8.3, từ 8.6 đến 8.8, 9.2, 9.3, từ 12.2 đến 12.5 và từ 13.2 đến 13.4.
- Một khóa học một học kỳ: các Mục từ 1.2 đến 1.7, từ 2.2 đến 2.8, từ 3.2 đến 3.4 và từ 4.2 đến 4.6. Sau đó đọc các Mục từ 5.2 đến 5.7, từ 6.2 đến 6.4, 6.6, 7.2 và 7.3.
