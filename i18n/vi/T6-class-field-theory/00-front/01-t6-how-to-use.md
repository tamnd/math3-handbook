---
title: "Cách dùng cuốn sách này"
source: content/T6-class-field-theory/00-front/01-t6-how-to-use.md
source_hash: "eafe3957"
translator: agent
reviewed_by: ""
---

Một số nguyên tố lẻ $p$ phân rã trong $\mathbb{Q}(i)$ khi và chỉ khi $p \equiv 1 \pmod 4$. Trong $10000$ số nguyên tố đầu tiên, có $4984$ số phân rã. Quy luật này là một đồng dư: số dư của $p$ modulo $4$ quyết định nó. Bây giờ hãy lấy đa thức $x^3 - 2$. Trong $10000$ số nguyên tố đầu tiên không kể $2$ và $3$, đa thức này có ba nghiệm modulo $p$ với $1634$ số nguyên tố, một nghiệm với $5010$ số nguyên tố, và không có nghiệm nào với $3354$ số nguyên tố. Không có đồng dư nào quyết định các số nguyên tố nào cho ba nghiệm, và Chương 10 chứng minh điều này. Nhưng trên trường $\mathbb{Q}(\sqrt{-3})$, trường phân rã của $x^3 - 2$ là một mở rộng cyclic bậc $3$, và ở đó một đồng dư trên các số nguyên tố của $\mathbb{Q}(\sqrt{-3})$ quyết định điều này. Lý thuyết trường lớp nói rằng đây không phải là một sự tình cờ. Với mỗi mở rộng abel $L$ của một trường số $K$, cách một số nguyên tố của $K$ phân rã trong $L$ chỉ phụ thuộc vào lớp của nó trong một nhóm mà chỉ riêng $K$ xác định. Cột mốc của cuốn sách là định lý này, luật thuận nghịch Artin, với một chứng minh đầy đủ. @fig:t6-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:t6-chapter-graph {fig=t6-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên rút gọn. Mỗi hộp ghi tên phần của nó, và các hộp của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó.
:::

## Vì sao nên đọc

Một mở rộng Galois $L/K$ của các trường số có nhóm Galois abel là một trường lớp. Lý thuyết trường lớp tìm tất cả các trường này từ số học của $K$. Nhóm Galois của $L/K$ là một thương của nhóm lớp idele $C_K$, một nhóm mà chỉ riêng $K$ xác định. Ánh xạ từ $C_K$ vào nhóm Galois gửi lớp của mỗi số nguyên tố không phân nhánh trong $L$ đến phần tử Frobenius của nó. Hạt nhân của ánh xạ là nhóm các chuẩn từ $L$. Mỗi nhóm con mở có chỉ số hữu hạn trong $C_K$ là nhóm chuẩn của đúng một mở rộng abel. Trên $\mathbb{Q}$, các mở rộng này là các trường con của các trường chia đường tròn. Với một số $n > 0$ không có ước chính phương và $n \not\equiv 3 \pmod 4$, trường lớp Hilbert của $\mathbb{Q}(\sqrt{-n})$ quyết định các số nguyên tố nào có dạng $x^2 + ny^2$.

Cuốn sách chứng minh các định lý này bằng một phương pháp duy nhất. Một trường $K$ có một môđun $C_K$ với một tác động của nhóm Galois: nhóm nhân $K^\times$ khi $K$ là một trường địa phương, và nhóm lớp idele khi $K$ là một trường số. Hai sự kiện về đối đồng điều của môđun này cho toàn bộ lý thuyết: $H^1 = 0$, và $H^2$ là nhóm cyclic có cấp bằng cấp của nhóm. Từ hai sự kiện này, định lý Tate cho một đẳng cấu từ $C_K$ modulo các chuẩn lên nhóm Galois đã abel hóa. Cuốn sách chứng minh định lý Tate một lần, trong Chương 2. Các chương địa phương chứng minh hai sự kiện cho $K^\times$, và các chương toàn cục chứng minh chúng cho các lớp idele. Sau đó lý thuyết của Lubin và Tate làm cho ánh xạ địa phương trở nên tường minh, và ánh xạ toàn cục là tích của các ánh xạ địa phương.

Khi học xong cuốn sách, bạn có thể:

- tính các nhóm đối đồng điều Tate và các thương Herbrand, và dùng định lý Tate;
- tính nhóm Brauer của một trường địa phương và bất biến của một đại số cyclic;
- tìm nhóm chuẩn của một mở rộng abel của $\mathbb{Q}_p$, và mở rộng ứng với một nhóm con mở cho trước;
- dựng các mở rộng Lubin-Tate và đọc ra các nhóm Galois và các nhóm phân nhánh của chúng;
- làm việc với các adele, các idele, các môđun và các nhóm lớp tia;
- phát biểu và dùng luật thuận nghịch Artin ở dạng với idele và ở dạng với iđêan, và tính các dẫn tử;
- tìm trường lớp Hilbert của một trường bậc hai nhỏ, và quyết định các số nguyên tố nào có dạng $x^2 + ny^2$ với một số $n$;
- chứng minh định lý mật độ Chebotarev và tính mật độ của các kiểu phân tích của một đa thức;
- quyết định từ dữ liệu địa phương xem một đại số đơn tâm trên một trường số có phân rã hay không, và một dạng toàn phương trên một trường số có đẳng hướng hay không;
- phát biểu đối ngẫu Tate cho các môđun hữu hạn trên các trường địa phương, và tính một đặc trưng Euler.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học đã học xong hai cuốn sách. Từ T5 Trường địa phương bạn cần các trường địa phương và các mở rộng của chúng. Bạn cần chỉ số của các lũy thừa bậc $n$ trong $K^\times$ (@sec:lcdv-powers), các chuẩn trên các phần tử khả nghịch của một mở rộng không phân nhánh (@sec:lunr-local), và các nhóm phân nhánh của các mở rộng chia đường tròn của $\mathbb{Q}_p$ theo cách đánh số trên (@sec:lrmg-cyclotomic). Bạn cũng cần ký hiệu Hilbert bậc $2$ cùng các công thức của nó (@sec:lqfm-formulas), định lý xấp xỉ yếu (@sec:labs-approximation) và bổ đề Krasner (@sec:lext-krasner). Từ A10 Đại số đồng điều bạn cần đối đồng điều của nhóm. Đó là đối đồng điều của các nhóm cyclic (@sec:grco-cyclic), bổ đề Shapiro cùng ánh xạ hạn chế và ánh xạ đối hạn chế (@sec:grco-subgroups), Định lý 90 của Hilbert cùng lý thuyết Kummer (@sec:grco-galois), nhóm Brauer của một mở rộng Galois như $H^2$ (@sec:grco-brauer), và dãy khớp nâng và hạn chế (@sec:grss-normal-subgroup).

Một số công cụ đến từ các cuốn sách trước. Từ T2 Lý thuyết số đại số bạn cần phần tử Frobenius (@sec:ramk-frobenius), định lý về các phần tử $S$-khả nghịch (@sec:unth-s-units), trong các Chương 7 và 8, và hàm zeta Dedekind với cực điểm của nó tại $1$ (@sec:dzet-formula) cùng mật độ Dirichlet, trong Chương 10. Từ A5 Lý thuyết Galois bạn cần tôpô Krull (@sec:igal-krull) và nhóm Galois của một trường hữu hạn như $\hat{\mathbb{Z}}$ (@sec:igal-closure-fp), từ Chương 2 trở đi. Từ A6 Môđun bạn cần các đại số đơn tâm (@sec:csa-central-simple) và định lý Skolem-Noether (@sec:csa-skolem-noether), trong các Chương 3 và 11. Từ A3 Nhóm bạn cần các $p$-nhóm và tâm của chúng (@sec:act-class-equation), trong Chương 1. Từ T1 Lý thuyết số sơ cấp bạn cần các ký hiệu thặng dư lũy thừa và luật thuận nghịch bậc hai, trong Chương 8.

Bao đóng của cuốn sách này chứa A1 đến A7, A10, F1, F3, F6, G1, N1, N2, N3, N5, T1, T2, T5 và các cuốn sách phổ thông S1 đến S21, S23 và S24. Cuốn sách không giả định lý thuyết số giải tích vượt quá T2, các biểu diễn của nhóm hữu hạn hay đối đồng điều étale. Không chứng minh nào dùng một miền không có không điểm của một hàm $L$ hay một hàm $L$ Artin. Hãy làm bài kiểm tra @sec:t6-are-you-ready trước. Bài kiểm tra mất khoảng một giờ. Mỗi đáp án nêu tên mục của một cuốn sách trước dạy kỹ năng đó.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một mục mở đầu với một câu hỏi và một phép tính nhỏ trên một trong các ví dụ của kho dưới đây.
2. Mục tiêu và kiến thức cần có.
3. Các mục, nhiều nhất là chín. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải.
4. “Tự kiểm tra” ở cuối mỗi mục: ba câu hỏi ngắn, với đáp án ở cuối chương.
5. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu, và các sách khác.
6. Một bản tóm tắt, với một bảng các ký hiệu của chương.
7. Mười lăm đến mười tám bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục, và bốn sao (★★★★) là các bài khó hơn, mỗi bài lấy từ một nguồn mà lời giải nêu tên. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý tổng quát, hãy kiểm tra định lý trên $\mathbb{Q}$, trên $\mathbb{Q}_p$ hoặc trên một trường bậc hai. Sau khi đọc chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ các quy tắc sau.

- Mỗi định lý được thấy trước hết trên $\mathbb{Q}$, $\mathbb{Q}_p$ hoặc một trường bậc hai.
- Mỗi con số mà một câu khẳng định đều nằm trong một bảng, và một chương trình của `examples/T6` tính bảng đó.
- Mỗi chương kiểm tra các dấu của nó trên một ví dụ: các mở rộng không phân nhánh, $\mathbb{C}$ trên $\mathbb{R}$, hoặc các trường chia đường tròn trên $\mathbb{Q}$. Các phép kiểm tra nằm trong mục ký hiệu dưới đây.
- Trước mỗi chứng minh dài, văn bản nêu kế hoạch của nó trong bốn dòng, và chứng minh đi theo kế hoạch đó.
- Một định lý mà cuốn sách phát biểu nhưng không chứng minh được đánh dấu “chỉ phát biểu”, kèm nguồn của nó. Tại chỗ đó văn bản nói rằng định lý không được chứng minh ở đây.
- Từ “còn mở” luôn đi với một ngày. Một bài toán còn mở vào ngày đó theo các nguồn mà văn bản nêu tên. Văn bản không gọi một bài toán là còn mở nếu không có một ngày như vậy.

Không kết quả nào có chứng minh đầy đủ dựa vào một định lý chỉ được phát biểu. Các định lý chỉ phát biểu là các nhận xét và các chỉ dẫn. Đó là định lý của Nakayama và Tate về hai bậc kề nhau, công thức Schmid trong đặc số $p$, và lý thuyết trường lớp của các trường toàn cục hàm. Đó cũng là chặn trên số hệ thức của nhóm Galois của một tháp trường lớp, định lý Chebotarev với mật độ tự nhiên cùng các dạng hiệu dụng của nó, và định lý rằng mỗi đại số đơn tâm trên một trường số là cyclic. Các định lý cuối là định lý Grunwald-Wang ở dạng đầy đủ, công thức đặc trưng Euler cho mỗi môđun hữu hạn trên một trường địa phương, và dãy Poitou-Tate cùng đặc trưng Euler toàn cục. Ở nơi cuốn sách dùng một trong các định lý này trong một ví dụ, văn bản nói rõ điều đó.

Cuốn sách chứng minh lý thuyết toàn cục cho các trường số. Nó chứng minh lý thuyết địa phương cho mọi trường địa phương, kể cả các trường $\mathbb{F}_q((t))$ có đặc số $p$. Với các trường toàn cục có đặc số $p$, nó phát biểu các kết quả kèm một nguồn, và nói các bước nào thay đổi.

## Kho ví dụ

Các ví dụ sau chạy suốt cuốn sách.

- Trường $\mathbb{Q}_p$ cùng các mở rộng bậc hai và các mở rộng chia đường tròn của nó, các mở rộng không phân nhánh của một trường địa phương, và các trường $\mathbb{R}$ và $\mathbb{C}$.
- Trường $\mathbb{F}_q((t))$, với môđun Carlitz của T5 là nhóm Lubin-Tate của nó.
- Các trường bậc hai $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-5})$, $\mathbb{Q}(\sqrt{-14})$, $\mathbb{Q}(\sqrt{-23})$ và $\mathbb{Q}(\sqrt{-30030})$.
- Các trường chia đường tròn $\mathbb{Q}(\zeta_m)$, trường $\mathbb{Q}(\sqrt[3]{2})$ và trường $\mathbb{Q}(\sqrt{13}, \sqrt{17})$.
- Các đại số quaternion trên $\mathbb{Q}$, với các quaternion Hamilton là đại số đầu tiên trong số đó.

Bạn có thể kiểm tra một số con số ngay bây giờ. Các chuẩn từ $\mathbb{C}$ xuống $\mathbb{R}$ là các số thực dương, nên $\mathbb{R}^\times$ modulo các chuẩn có hai phần tử, bằng số phần tử của $\operatorname{Gal}(\mathbb{C}/\mathbb{R})$. Nhóm lớp của $\mathbb{Q}(\sqrt{-23})$ có cấp $3$, và trường phân rã của $x^3 - x - 1$ là một mở rộng không phân nhánh bậc $3$ của $\mathbb{Q}(\sqrt{-23})$. Chương 9 chứng minh rằng nó là trường lớp Hilbert. Các quaternion Hamilton trên $\mathbb{Q}$ có bất biến địa phương $1/2$ tại $2$ và tại $\infty$, và $0$ tại các chỗ khác. Tổng các bất biến bằng $0$ trong $\mathbb{Q}/\mathbb{Z}$, như Chương 8 chứng minh cho mỗi đại số đơn tâm trên một trường số.

## Ký hiệu

$K$, $L$ và $M$ là các trường, và $L/K$ là hữu hạn và Galois trừ khi văn bản nói khác. $G = \operatorname{Gal}(L/K)$, hoặc $G$ là một nhóm hữu hạn, và $H$ là một nhóm con. $G_K = \operatorname{Gal}(K^{\mathrm{sep}}/K)$ là nhóm Galois tuyệt đối. $K^{\mathrm{ab}}$ và $K^{\mathrm{ur}}$ là mở rộng abel cực đại và mở rộng không phân nhánh cực đại của $K$ trong $K^{\mathrm{sep}}$. $n = [L : K]$, và $n_v = [L_w : K_v]$ là bậc địa phương tại một chỗ $w$ nằm trên $v$, với $G_w \subseteq G$ là nhóm phân rã của $w$. Một trường địa phương là một trường địa phương không archimedes, như trong T5. Văn bản gọi tên $\mathbb{R}$ và $\mathbb{C}$ mỗi lần. Với một trường địa phương, $\mathcal{O}_K$ là vành các số nguyên, $U_K$ là nhóm các phần tử khả nghịch, $U_K^{(i)} = 1 + \mathfrak{m}^i$, $\pi$ là một phần tử đơn trị hóa và $q$ là số phần tử của trường thặng dư.

$\hat H^q(G, M)$ là đối đồng điều Tate của một nhóm hữu hạn, với mọi $q \in \mathbb{Z}$, và $H^q(K, M) = H^q(G_K, M)$ với một $G_K$-môđun rời rạc. $N_G = \sum_{\sigma \in G} \sigma$ là phần tử chuẩn và $I_G$ là iđêan bổ sung. Với một nhóm cyclic, $h(M) = |\hat H^0(G, M)|/|\hat H^1(G, M)|$ là thương Herbrand. Chữ $h$ không bao giờ chỉ một số lớp, và số lớp của $K$ là $h_K$. $\operatorname{Br}(K)$ là nhóm Brauer và $\operatorname{inv}_K$ là ánh xạ bất biến. $u_{L/K}$ là lớp cơ bản, không phải lớp cơ bản của một đa tạp.

$\operatorname{rec}_K$ là ánh xạ thuận nghịch địa phương, $\operatorname{rec}_{L/K}$ là ánh xạ thuận nghịch của một thành hệ lớp, và $\operatorname{Art}_{L/K}$ là ánh xạ Artin toàn cục. Các chữ $\varphi$ và $\psi$ vẫn là các hàm Herbrand của T5. $F_f$ là một nhóm hình thức Lubin-Tate, $[a]_f$ là các tự đồng cấu của nó và $\Lambda_n$ là các điểm $\pi^n$-xoắn của nó. $K_{\pi,n} = K(\Lambda_n)$ là một trường Lubin-Tate, và $K_m$ là mở rộng không phân nhánh bậc $m$ của một trường địa phương. $\mathbb{A}_K$, $\mathbb{I}_K$ và $C_K$ là các adele, các idele và các lớp idele. $\mathfrak{m} = \mathfrak{m}_0 \mathfrak{m}_\infty$ là một môđun, $\mathrm{Cl}_{\mathfrak{m}}$ là nhóm lớp tia và $K_{\mathfrak{m}}$ là trường lớp tia. $H_K$ là trường lớp Hilbert, và $H$ không có chỉ số dưới là một nhóm con. $(a, b)_v$ là ký hiệu Hilbert bậc $n$ tại $v$. $M^D = \operatorname{Hom}(M, \mu)$ là đối ngẫu Cartier, với $\mu$ là nhóm mọi căn của đơn vị trong $K^{\mathrm{sep}}$.

Các dấu của lý thuyết trường lớp khác nhau từ sách này sang sách khác. Cuốn sách này cố định chúng một lần.

- Phần tử Frobenius là Frobenius số học: nó tác động lên trường thặng dư như $x \mapsto x^q$.
- $\hat H^{-2}(G, \mathbb{Z}) = H_1(G, \mathbb{Z}) \cong I_G/I_G^2 \cong G^{\mathrm{ab}}$, với $g - 1 \mapsto g$.
- Với ánh xạ nối $\delta$ ở thừa số thứ nhất của một tích cup, $\delta(a \cup b) = \delta a \cup b$.
- Lớp cơ bản $u_{L/K}$ có bất biến $1/[L : K]$. Ánh xạ thuận nghịch gửi $a$ đến $g$ khi và chỉ khi lớp của $a$ trong $\hat H^0$ là $\bar g \cup u_{L/K}$.
- Ánh xạ $r_\pi$ của Lubin và Tate gửi một phần tử khả nghịch $u$ đến tác động của $[u^{-1}]_f$ lên các điểm xoắn.
- Ký hiệu Hilbert là $(a, b)_v = \operatorname{rec}_v(b)(\alpha)/\alpha$ với $\alpha^n = a$.

Với các lựa chọn này, cuốn sách kiểm tra bốn phép thử về dấu. $\operatorname{rec}_K(\pi)$ tác động lên $K^{\mathrm{ur}}$ như phần tử Frobenius. $\operatorname{rec}_{\mathbb{R}}(-1)$ là phép liên hợp phức. Với một phần tử khả nghịch $u \in \mathbb{Z}_p^\times$, $\operatorname{rec}_{\mathbb{Q}_p}(u)$ tác động lên các căn của đơn vị bậc lũy thừa của $p$ như $\zeta \mapsto \zeta^{u^{-1}}$. Ký hiệu Artin của một số nguyên tố $p \nmid m$ tác động lên $\mathbb{Q}(\zeta_m)$ như $\zeta \mapsto \zeta^p$. Một tham chiếu như “T5, Định lý 7.4” chỉ đến một kết quả của T5.

## Bốn phần

Phần I, các Chương 1 và 2, là đối đồng điều. Chương 1 dựng các nhóm Tate $\hat H^q(G, M)$ với mọi $q \in \mathbb{Z}$, cùng dãy khớp dài của chúng, ánh xạ hạn chế, ánh xạ đối hạn chế và đồng cấu chuyển. Chương này chứng minh định lý cơ sở chuẩn tắc, tính tuần hoàn với các nhóm cyclic, các tính chất của thương Herbrand, và định lý rằng một môđun có $H^1 = H^2 = 0$ với mọi nhóm con là tầm thường về đối đồng điều. Chương 2 dựng các tích cup ở mọi bậc và chứng minh định lý Tate. Chương này định nghĩa một thành hệ lớp cùng ánh xạ thuận nghịch của nó, và chứng minh đẳng cấu thuận nghịch, tính hàm tử của nó, và định lý giới hạn chuẩn.

Phần II, các Chương 3 đến 5, là lý thuyết trường lớp địa phương. Chương 3 tính nhóm Brauer của một trường địa phương, $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$, và của $\mathbb{R}$. Vậy một trường địa phương cho một thành hệ lớp. Chương 4 chứng minh luật thuận nghịch địa phương, trường hợp không phân nhánh và tính hàm tử, và nghiên cứu các nhóm chuẩn, ký hiệu Hilbert bậc $n$ và ký hiệu hiền. Chương 5 dựng các nhóm hình thức của Lubin và Tate cùng các điểm xoắn của chúng. Chương này chứng minh định lý tồn tại địa phương và $K^{\mathrm{ab}} = K_\pi K^{\mathrm{ur}}$, tìm các nhóm phân nhánh trên của $K^{\mathrm{ab}}$, và chứng minh định lý Hasse-Arf cho các mở rộng abel.

Phần III, các Chương 6 đến 9, là lý thuyết trường lớp toàn cục. Chương 6 dựng các adele và các idele, chứng minh định lý xấp xỉ mạnh và tính compact của $C_K^1$, và biến các nhóm lớp tia thành các thương của $C_K$. Chương 7 tính đối đồng điều của các idele. Chương này chứng minh hai bất đẳng thức, $H^1(G, C_L) = 0$, và định lý chuẩn Hasse. Chứng minh của bất đẳng thức thứ hai là đại số, nên không hàm $L$ nào xuất hiện trước Chương 10. Chương 8 chứng minh rằng nhóm Brauer của một trường số nhúng vào tổng các nhóm Brauer địa phương, và rằng tổng các bất biến địa phương bằng $0$. Vậy các lớp idele cho một thành hệ lớp, và luật thuận nghịch Artin suy ra từ đó. Chương 8 cũng cho dạng với iđêan, luật thuận nghịch Hilbert và luật thuận nghịch lũy thừa. Chương 9 chứng minh định lý tồn tại, dựng các trường lớp tia và trường lớp Hilbert, và chứng minh định lý Kronecker-Weber. Chương này trình bày lý thuyết giống, định lý iđêan chính và các tháp trường lớp.

Phần IV, các Chương 10 đến 12, cho các ứng dụng. Chương 10 chứng minh định lý mật độ Chebotarev từ các hàm $L$ của các đặc trưng lớp tia. Chương 11 chứng minh định lý Albert-Brauer-Hasse-Noether, sự bằng nhau của chu kỳ và chỉ số trên một trường số, và định lý Hasse-Minkowski trên một trường số. Chương này cũng trình bày định lý Grunwald-Wang cùng phản ví dụ của nó và phép tính $H^3$ của Tate. Chương 12 chứng minh đối ngẫu Tate địa phương cho các môđun hữu hạn, tính các đặc trưng Euler, và phát biểu các định lý đối ngẫu toàn cục.

## Chương trình và Lean

Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/T6` của mã nguồn cuốn sách, kèm các phép kiểm thử để kiểm tra nó. Gói của các Chương 1 và 2 là `examples/T6/tate`. Nó tính các nhóm Tate của các nhóm nhỏ bằng dạng chuẩn Smith, các thương Herbrand, đồng cấu chuyển từ một bảng các lớp kề, và các tích cup của các đối xích với các nhóm cyclic. Các gói sau tính các nhóm chuẩn của các mở rộng của $\mathbb{Q}_p$, các ký hiệu Hilbert, các nhóm hình thức Lubin-Tate, các ánh xạ Artin, các trường lớp, các mật độ của định lý Chebotarev và các bất biến địa phương. Các gói tính toán với số nguyên và phân số chính xác. Một chương trình tìm ra một trường hợp sai chứ không chứng minh một khẳng định, nên văn bản chứng minh mỗi khẳng định và dùng chương trình để kiểm tra.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc Lean. Thư viện của bộ sách dự định có một module cho mỗi chương của cuốn sách này. Trong phiên bản mà chúng tôi dùng, Mathlib có đối đồng điều Tate của một nhóm hữu hạn, đối đồng điều của nhóm cùng bổ đề Shapiro và Định lý 90 của Hilbert, vành adele và nhóm lớp idele của một trường số, các luật nhóm hình thức, các đại số quaternion và nhóm Brauer. Nó không có thương Herbrand, không có định lý cơ sở chuẩn tắc, không có tích cup trên các nhóm Tate, không có thành hệ lớp, không có lý thuyết trường lớp địa phương hay toàn cục, không có nhóm hình thức Lubin-Tate và không có định lý Chebotarev.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Chương trình của @fig:t6-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi mục mà các mục của nó dùng. Mỗi lộ trình cũng chứa mục mở đầu của mỗi chương mà nó đi vào, và mục này không chứng minh gì mà một mục sau dùng đến.

- Lộ trình ngắn nhất tới cột mốc: các Mục 1.2 đến 1.8, 2.2 đến 2.7, 3.2 đến 3.6, 4.2 đến 4.5 và 5.2 đến 5.6. Rồi các Mục 6.2 đến 6.8, 7.2 đến 7.7 và 8.2 đến 8.5. Lộ trình này chứng minh luật thuận nghịch Artin ở dạng với idele.
- Chỉ lý thuyết trường lớp địa phương: các Mục 1.2 đến 1.8, 2.2 đến 2.7, 3.2 đến 3.7, 4.2 đến 4.7 và 5.2 đến 5.7.
- Trường lớp Hilbert và các số nguyên tố $x^2 + ny^2$: lộ trình ngắn nhất, rồi các Mục 5.7, 8.6, 9.2, 9.3, 9.5 và 9.6.
- Định lý Chebotarev: lộ trình ngắn nhất, rồi các Mục 5.7, 8.6, 9.2, 9.3 và 10.2 đến 10.7.
- Các nhóm Brauer và định lý Hasse-Minkowski: lộ trình ngắn nhất, rồi các Mục 3.7, 7.8 và 11.2 đến 11.7.
- Đối ngẫu Tate địa phương: các Mục 1.2 đến 1.8, 2.2 đến 2.7, 3.2 đến 3.6, 4.2 đến 4.6, 5.2 đến 5.6 và 12.2 đến 12.6.
- Một khóa học hai học kỳ. Học kỳ thứ nhất là lý thuyết địa phương: các Mục 1.2 đến 1.8, 2.2 đến 2.7, 3.2 đến 3.7, 4.2 đến 4.7, 5.2 đến 5.7 và 12.2 đến 12.5. Học kỳ thứ hai là lý thuyết toàn cục: các Mục 6.2 đến 6.8, 7.2 đến 7.8, 8.2 đến 8.7, 9.2 đến 9.7 và 10.2 đến 10.7.
