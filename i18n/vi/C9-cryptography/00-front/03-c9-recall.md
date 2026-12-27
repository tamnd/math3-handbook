---
title: "Những gì C9 nhắc lại từ T4 và P1"
source: content/C9-cryptography/00-front/03-c9-recall.md
source_hash: "32b6cd63"
translator: agent
reviewed_by: ""
---

Cuốn sách này không định nghĩa lại những gì T4, P1 và phần còn lại của bao đóng của nó đã định nghĩa. Trang này liệt kê những gì nó nhắc lại, mỗi nhóm ý tưởng một đoạn ngắn, theo thứ tự các chương dùng chúng lần đầu. Mỗi đoạn nêu các nhãn của những cuốn trước, nên bạn có thể mở chính định nghĩa hay định lý đó. Trang này kết thúc bằng các hệ nhỏ đi suốt cuốn sách. Một chương trình Python ngắn đã kiểm tra mọi con số của trang này.

## Dùng từ Chương 1 trở đi

**Xác suất có điều kiện.** P1 đã định nghĩa $\mathbb{P}(A \mid B)$ (@def:conditional-probability) và chứng minh công thức xác suất toàn phần và công thức Bayes (@thm:total-probability, @thm:bayes). Cận hợp nói rằng xác suất của một hợp không vượt quá tổng các xác suất (@thm:union-bound). Chương nào cũng dùng các quy tắc này, và Chương 1 dùng chúng để phát biểu độ mật hoàn hảo.

**Kỳ vọng và các bất đẳng thức của nó.** Kỳ vọng của một biến ngẫu nhiên rời rạc là tổng các giá trị của nó với trọng số là các xác suất của chúng (@def:expectation-discrete). Bất đẳng thức Markov dùng kỳ vọng để chặn xác suất để một biến ngẫu nhiên không âm nhận giá trị lớn (@thm:markov-inequality). Bất đẳng thức Chebyshev dùng phương sai (@thm:chebyshev-inequality), và bất đẳng thức Jensen so sánh $\varphi(\mathbb{E}[X])$ với $\mathbb{E}[\varphi(X)]$ cho một hàm lồi $\varphi$ (@thm:jensen). Chương 2 cần bất đẳng thức Chebyshev cho các biến chỉ độc lập từng đôi. Các Chương 8 và 9 dùng bất đẳng thức Jensen cho các thuật toán chạy một kẻ tấn công hai lần.

**Các cận đuôi.** Trung bình của $n$ biến độc lập nhận giá trị trong một khoảng có độ dài 1 lệch khỏi kỳ vọng của nó từ $\varepsilon$ trở lên với xác suất không quá $2e^{-2n\varepsilon^2}$ (@thm:hoeffding). Cận Chernoff cũng thuộc loại này (@thm:chernoff-bound). Nhờ đó Chương 1 biến một lợi thế nhỏ thành một điều gần như chắc chắn.

**Khoảng cách của hai phân phối.** Khoảng cách biến phân toàn phần là hiệu lớn nhất giữa hai xác suất mà hai phân phối cho cùng một biến cố (@def:total-variation). Nó bằng nửa tổng các hiệu (@prop:markov-tv-formula), và một phép ghép cặp cho một cận trên của nó (@lem:coupling-inequality). Chương 1 hiểu nó là lợi thế lớn nhất mà một kẻ tấn công có thể có, và các Chương 2, 9 và 10 dùng lại nó.

**Bài toán ngày sinh.** Trong $n$ lựa chọn đều và độc lập từ $N$ giá trị, xác suất để tất cả khác nhau không quá $e^{-n(n-1)/(2N)}$ (@prop:birthday). Số cặp bằng nhau có kỳ vọng $n(n-1)/(2N)$, nên một sự lặp lại có xác suất không quá số này. Các Chương 2, 3 và 4 dùng cả hai cận.

**Thời gian chạy.** D1 đã định nghĩa thời gian chạy của một thuật toán như một hàm của kích thước đầu vào (@def:running-time), và ký hiệu $O(g(n))$ (@def:big-o). Chương 1 dựng khái niệm kẻ tấn công hiệu quả trên hai định nghĩa này.

## Dùng từ Chương 2 trở đi

**Bộ sinh cho mô phỏng.** Bộ sinh số giả ngẫu nhiên của P1 là một ánh xạ trên một tập trạng thái hữu hạn (@def:pseudorandom-generator). Sớm muộn gì nó cũng lặp lại (@prop:sim-period), và RANDU là một bộ sinh tồi (@alg:randu). Một thanh ghi dịch phản hồi tuyến tính trên $\mathbb{F}_2$ với $n$ ô có chu kỳ không quá $2^n - 1$ (@def:ffld-lfsr, @prop:ffld-lfsr-period). Các bộ sinh như vậy phục vụ cho mô phỏng. Chương 2 định nghĩa một loại mạnh hơn, mà không kẻ tấn công hiệu quả nào phân biệt được đầu ra của nó với các bit ngẫu nhiên.

**Lũy thừa nhanh.** T1 tính $a^e \bmod n$ với không quá $2\log_2 e$ phép nhân (@alg:zn-power-mod, @prop:zn-power-cost). Các Chương 2, 5, 6, 8 và 9 dùng nó trong mỗi sơ đồ.

**Số chính phương modulo $n$.** Tiêu chuẩn Euler cho biết $a$ có phải là một số chính phương modulo một số nguyên tố hay không (@thm:qres-euler-criterion). Một số chính phương modulo một số nguyên tố $p \equiv 3 \pmod 4$ có căn $a^{(p+1)/4}$ (@prop:qres-root-3-mod-4), và thuật toán Tonelli-Shanks tìm một căn cho mọi số nguyên tố lẻ (@thm:qres-tonelli-shanks). Modulo tích của hai số nguyên tố lẻ khác nhau, một số chính phương khả nghịch có bốn căn (@prop:qres-mod-n-count). Ký hiệu Jacobi tính được mà không cần phân tích ra thừa số (@def:rcp-jacobi, @alg:rcp-jacobi). Chương 2 dùng các số chính phương trong một bộ sinh, Chương 5 dùng chúng trong sơ đồ Rabin, và Chương 6 dùng chúng để phá một giả thiết.

## Dùng từ Chương 3 trở đi

**Trường hữu hạn.** Với mỗi lũy thừa nguyên tố $q$ có một trường với $q$ phần tử (@def:ffld-finite-field, @thm:ffld-existence). A5 nhân trong trường có 256 phần tử, mà các phần tử của nó là các byte (@alg:ffld-arith). Chương 3 dùng trường này trong AES, và Chương 4 dùng các trường lớn hơn trong các mã xác thực.

## Dùng từ Chương 4 trở đi

**Nghiệm của đa thức.** Một đa thức khác không bậc $d$ trên một miền nguyên có không quá $d$ nghiệm trong miền đó (@prop:idom-roots). Chương 4 biến điều này thành một bằng chứng cho biết ai đã viết một văn bản, và Chương 9 biến nó thành các chứng minh ngắn.

**Phương pháp rho.** Phương pháp Pollard tìm một giá trị lặp lại trong một dãy $x_{i+1} = f(x_i)$ mà chỉ cần ít bộ nhớ (@alg:prt-pollard-rho, @prop:prt-rho-birthday). Một bước ngẫu nhiên trên $n$ phần tử gặp lại chính nó sau trung bình khoảng $\sqrt{\pi n/2}$ bước (@thm:eccr-rho-bound). Chương 4 dùng nó để tìm va chạm của hàm băm, và Chương 6 dùng nó để tìm lôgarit.

## Dùng từ Chương 5 trở đi

**RSA.** F1 đã chứng minh rằng lũy thừa $d$ hoàn tác lũy thừa $e$ modulo $N = pq$ (@prop:pc-rsa-correct). T1 làm cho việc giải mã nhanh hơn bằng định lý phần dư Trung Hoa (@thm:zn-crt-map, @alg:zn-crt, @prop:prt-rsa-crt). Hàm Carmichael $\lambda_C(N)$ là số mũ nhỏ nhất đưa mọi phần tử khả nghịch về 1 (@def:ord-carmichael), và với $N = pq$ nó là bội chung nhỏ nhất của $p - 1$ và $q - 1$ (@prop:ord-carmichael-formula). Chứng minh của F1 chỉ cần $ed \equiv 1$ modulo $p - 1$ và modulo $q - 1$, nên có thể lấy $d$ là nghịch đảo của $e$ modulo $\lambda_C(N)$. Chương 5 nghiên cứu những gì một kẻ tấn công có thể làm.

**Số nguyên tố và thừa số.** T1 kiểm tra tính nguyên tố bằng phép thử Miller-Rabin, trong đó không quá một phần tư số cơ sở cho kết quả sai với một hợp số lẻ (@alg:prt-miller-rabin, @thm:prt-miller-rabin). Nó phân tích ra thừa số bằng các phương pháp của Fermat và Pollard (@prop:prt-fermat-factor, @alg:prt-pollard-p-1). Chương 5 dùng phép thử để tạo khóa, và dùng các phương pháp kia để nói những khóa nào là xấu.

**Phân số hội tụ.** Nếu một phân số $p/q$ cách $x$ một khoảng nhỏ hơn $1/(2q^2)$ thì nó là một phân số hội tụ của $x$. T1 đã chứng minh điều này cho $x$ vô tỉ (@thm:cfr-legendre-criterion). Chương 5 cần trường hợp $x$ hữu tỉ cho tấn công Wiener, và chứng minh nó ở đó.

## Dùng từ Chương 6 trở đi

**Cấp và lôgarit.** Mỗi số nguyên tố $p$ có một căn nguyên thủy (@thm:ord-primitive-p). Các lũy thừa của một phần tử $g$ có cấp $n$ chỉ phụ thuộc vào số mũ modulo $n$ (@prop:ord-divides). Số mũ đó là lôgarit rời rạc (@def:ord-index). Phương pháp bước nhỏ bước lớn tìm nó với khoảng $2\sqrt{n}$ phép nhân (@alg:ord-bsgs), và phương pháp Pohlig-Hellman quy nó về các ước nguyên tố của $n$ (@prop:eccr-pohlig-hellman). Chương 6 hỏi trong các phương pháp này, phương pháp nào có thể cải tiến.

**Nhóm cyclic.** Trong một nhóm hữu hạn, cấp của một nhóm con là ước của cấp của nhóm (@thm:cos-lagrange). Một nhóm cyclic cấp $n$ có đúng một nhóm con cho mỗi ước của $n$ (@thm:cos-cyclic-subgroups). Vì vậy trong một nhóm có cấp nguyên tố, mọi phần tử trừ phần tử đơn vị đều là phần tử sinh, và các Chương 6, 8 và 9 dùng các nhóm như vậy.

## Dùng từ Chương 7 trở đi

**Nhóm của một đường cong.** T4 đã định nghĩa nhóm các điểm của một đường cong eliptic (@def:glaw-group, @thm:glaw-group-law) cùng các công thức của nó (@prop:glaw-formulas). Trên $\mathbb{F}_q$, số điểm cách $q + 1$ không quá $2\sqrt{q}$ (@thm:ecff-hasse), và nhóm là tích của không quá hai nhóm cyclic (@thm:ecff-structure). Một đường cong là siêu kỳ dị khi $p$ chia hết vết Frobenius (@def:ecff-supersingular). Chương 7 dựa vào các sự kiện này để chọn các đường cong của mình.

**Lôgarit và chữ ký trên đường cong.** T4 đã định nghĩa bài toán lôgarit rời rạc trên một đường cong (@def:eccr-dlp), phép trao đổi khóa (@def:eccr-ecdh), thang Montgomery (@alg:eccr-ladder) và chữ ký ECDSA (@def:eccr-ecdsa, @prop:eccr-ecdsa-correct). Một số dùng một lần mà dùng cho hai thông điệp khác nhau thì làm lộ khóa (@prop:eccr-nonce-reuse). Các Chương 7 và 8 bắt đầu từ những điều này, và Chương 10 chỉ cần biết vài bit của mỗi số dùng một lần.

**Hạt nhân của phép rút gọn.** Lấy một đường cong với các hệ số nguyên. Các điểm hữu tỉ của nó có số nguyên tố $p$ trong mẫu số của các tọa độ, cùng với $O$, tạo thành một nhóm, và $t = x/y$ gần như cộng tính trên nhóm đó (@lem:tors-denominators, @thm:tors-filtration). Chương 7 dùng dạng $p$-adic để phá các đường cong dị thường.

**Đẳng giống và cặp ghép Weil.** Một đẳng giống là một ánh xạ giữa các đường cong tôn trọng cấu trúc nhóm (@def:isog-isogeny). Các công thức Vélu cho một đẳng giống có hạt nhân là một nhóm hữu hạn bất kỳ (@thm:isog-velu), và mỗi đẳng giống có một đối ngẫu (@thm:isog-dual). Khi đặc số không chia hết $n$, cặp ghép Weil đưa hai điểm có cấp là ước của $n$ đến một căn bậc $n$ của 1, và nó song tuyến tính (@def:isog-weil-pairing, @thm:isog-weil-properties). Thuật toán Miller tính nó (@alg:isog-miller). Chương 7 trước hết dùng cặp ghép để tấn công, rồi dùng nó để xây dựng.

## Dùng từ Chương 9 trở đi

**Đồ thị.** D1 đã định nghĩa đẳng cấu đồ thị (@def:graph-isomorphism), phép tô màu (@def:coloring) và đồ thị Petersen (@def:graph-petersen). Các chứng minh không tiết lộ tri thức đầu tiên của Chương 9 nói về chúng.

## Dùng từ Chương 10 trở đi

**Các nhóm con của $\mathbb{Z}^n$.** Các hàng của một ma trận nguyên tạo thành một cơ sở của $\mathbb{Z}^n$ khi và chỉ khi định thức của nó là $\pm 1$ (@prop:fab-unimodular). Khi $\det A \ne 0$, chỉ số của nhóm con sinh bởi các hàng là $|\det A|$ (@prop:fab-index-det).

**Vectơ trực giao và thể tích.** Quá trình Gram-Schmidt làm cho một cơ sở trở thành trực giao, lần lượt từng vectơ một (@alg:gram-schmidt, @thm:gram-schmidt). Giá trị tuyệt đối của một định thức là thể tích của hình hộp dựng trên các hàng (@thm:det-volume). Chương 10 dựng thuật toán LLL trên cả hai điều này.

**Phân phối chuẩn và hàm theta.** P1 đã nghiên cứu phân phối chuẩn (@def:normal-law). N5 đã định nghĩa hàm theta $\sum_n e^{-\pi n^2 t}$ và phát biểu phương trình hàm của nó, được chứng minh trong N8 (@def:gz-theta, @prop:gz-theta). Chương 10 đặt một phân phối chuẩn lên một dàn, và phương trình này cho biết nó trơn đến đâu trên $\mathbb{Z}$.

## Dùng từ Chương 11 trở đi

**Vành thương và đa thức chia đường tròn.** A4 đã dựng thương của một vành theo một iđêan (@def:rquo-quotient-ring) và thêm một nghiệm của một đa thức bất khả quy vào một trường (@thm:rquo-adjoin-root). Với $n$ là một lũy thừa của 2, $X^n + 1$ là đa thức chia đường tròn $\Phi_{2n}$ (@def:cycl-cyclotomic-polynomial). Nó bất khả quy trên $\mathbb{Q}$ (@thm:cycl-irreducible), và A5 đã tìm các nhân tử của nó modulo một số nguyên tố không chia hết chỉ số $2n$ (@thm:cycl-mod-q). Chương 11 làm việc trong vành $\mathbb{Z}_q[X]/(X^n + 1)$.

**Biến đổi Fourier rời rạc.** A2 đã định nghĩa phép biến đổi này trên $\mathbb{C}$ (@def:cip-dft, @prop:cip-dft-unitary). Chương 11 dùng phép biến đổi sinh đôi của nó trên một trường hữu hạn.

**Lấy mẫu loại bỏ.** Một bộ lấy mẫu rút từ một phân phối, rồi giữ lại hoặc loại bỏ mỗi lần rút sao cho các mẫu được giữ có một phân phối khác (@def:rejection-sampler, @thm:rejection-correct). Các chữ ký của Chương 11 loại bỏ những câu trả lời có thể làm lộ khóa.

## Các hệ xuyên suốt

Năm hệ nhỏ đi suốt cuốn sách.

- **Khóa RSA** với $N = 1019 \cdot 1013 = 1032247$ và $e = 3$. Ở đây $\lambda_C(N) = 515108$, và số mũ bí mật là $d = 171703$. Văn bản 2024 trở thành $2024^3 \bmod N = 461920$. Các Chương 5 và 8 dùng môđun này.
- **Nhóm có cấp 1019** modulo $P = 2039 = 2 \cdot 1019 + 1$, với phần tử sinh $g = 4$. Các bí mật 123 và 456 có các giá trị công khai 572 và 1777 và giá trị chung 348. Các Chương 6, 8 và 9 dùng nhóm này.
- **Ba đường cong trên $\mathbb{F}_{1019}$.** Đường cong $y^2 = x^3 - 3x + 41$ có 1021 điểm, một số nguyên tố. Đường cong $y^2 = x^3 + x$ có 1020 điểm và là siêu kỳ dị. Đường cong $y^2 = x^3 + 5x + 33$ có 1019 điểm và là dị thường. Các Chương 7, 8 và 10 dùng chúng.
- **Dàn** với cơ sở tốt $(4, 1), (1, 3)$ và cơ sở xấu $(23, 14), (37, 23)$. Định thức của nó là 11, và vectơ khác không ngắn nhất của nó là $(1, 3)$, có độ dài $\sqrt{10} = 3.162278$. Chương 10 dùng dàn này.
- **Một trường hợp nhỏ của sơ đồ Regev** với số chiều $n = 4$, môđun $q = 521$ và $m = 80$ phương trình, với các lỗi thuộc $\{-1, 0, 1\}$. Tổng của 80 lỗi không quá 80, và phép giải mã đúng khi tổng này nhỏ hơn $q/4 = 130.25$. Chương 10 dùng trường hợp này.
