---
title: "Mật mã trên đường cong eliptic"
source: content/C9-cryptography/07-elliptic-curves/index.md
source_hash: "0b445691"
translator: agent
reviewed_by: ""
---

T4 đã xây dựng nhóm các điểm của một đường cong eliptic trên một trường hữu hạn và đã dùng nhóm này cho trao đổi khóa Diffie-Hellman và cho chữ ký số. Một đường cong 256 bit cho mức an toàn gần bằng mức an toàn của một môđun RSA 3072 bit, nên khóa và thông điệp đều ngắn. Nhưng một luật nhóm trên giấy chưa phải là một chương trình an toàn. Một công thức có ngoại lệ làm lộ thông tin qua thời gian chạy, một điểm không nằm trên đường cong làm lộ khóa, và một số đường cong có một cấu trúc ẩn biến bài toán lôgarit rời rạc trên chúng thành một bài toán dễ. Chương này nói về các nguy cơ đó, và về cấu trúc có ích: cặp ghép. Cặp ghép cho một cuộc trao đổi khóa giữa ba bên trong một vòng và cho phép mã hóa gửi tới một cái tên.

Ba đường cong trên $\mathbb{F}_{1019}$ xuất hiện suốt chương. Đường cong nguyên tố $y^2 = x^3 - 3x + 41$ có 1021 điểm, một số nguyên tố, và đại diện cho P-256. Đường cong siêu kỳ dị $y^2 = x^3 + x$ có 1020 điểm và một cặp ghép vào $\mathbb{F}_{1019^2}$. Đường cong dị thường $y^2 = x^3 + 5x + 33$ có 1019 điểm, đúng bằng $p$, và bài toán lôgarit rời rạc trên đường cong này được giải trong vài bước. Mọi con số trong các ví dụ đều lấy từ gói Go `examples/C9/curves`. @fig:eccp-running cho thấy các điểm của đường cong nguyên tố.

::: figure fig:eccp-running {fig=c9-eccp-running width=0.5}
Hình vẽ 1020 điểm affine của đường cong nguyên tố $y^2 = x^3 - 3x + 41$ trên $\mathbb{F}_{1019}$; tính cả $O$ thì có 1021 điểm. Các điểm trông rải rác, nhưng chúng đối xứng qua đường nét đứt, vì $(x, y)$ và $(x, -y)$ đều là điểm của đường cong. Các điểm được đánh dấu là $G = (2, 166)$, $2G = (974, 532)$ và khóa công khai $K = 437G = (678, 407)$ của @ex:eccp-invalid-curve.
:::

## Mục tiêu

Sau chương này bạn có thể:

- kể tên các đường cong đang được dùng, phương trình, cấp của chúng và cỡ khóa tương ứng;
- giải thích vì sao bên nhận phải kiểm tra rằng một điểm nằm trên đường cong, và đếm số truy vấn của một tấn công khai thác việc thiếu bước kiểm tra này;
- chứng minh rằng luật cộng Edwards không có ngoại lệ khi $d$ không phải là một số chính phương, và chuyển qua lại giữa dạng Edwards, dạng Montgomery và thang Montgomery;
- tách một bội vô hướng thành hai nửa nhờ một tự đồng cấu;
- giải bài toán lôgarit rời rạc trên một đường cong có $p$ điểm bằng một phép nâng modulo $p^2$;
- tính bậc nhúng của một nhóm, và chuyển một bài toán lôgarit rời rạc vào một trường hữu hạn bằng cặp ghép Weil;
- dùng một cặp ghép biến đổi cho cuộc trao đổi khóa của Joux và cho hệ mã hóa của Boneh và Franklin, và phát biểu các giả thiết của chúng;
- mô tả đồ thị đẳng giống siêu kỳ dị, hàm băm của Charles, Goren và Lauter, và những gì tấn công năm 2022 đã phá được.

## Kiến thức cần có

Từ T4 bạn cần [[group-law-elliptic|luật nhóm]] của một đường cong ở dạng Weierstrass (@thm:glaw-group-law), [[torsion-point|điểm xoắn]] và dãy lọc của @thm:tors-filtration, và [[reduction-of-curve|phép rút gọn]] modulo một số nguyên tố (@thm:tors-reduction-injective). Từ chương về trường hữu hạn bạn cần [[hasse-bound|cận Hasse]] (@thm:ecff-hasse) và [[supersingular-curve|đường cong siêu kỳ dị]] (@def:ecff-supersingular). Từ chương về mật mã bạn cần [[elliptic-discrete-logarithm|lôgarit rời rạc trên đường cong eliptic]] (@def:eccr-dlp), [[montgomery-ladder|thang Montgomery]] (@alg:eccr-ladder), phép quy về của Pohlig-Hellman (@prop:eccr-pohlig-hellman) và cận của phương pháp rho (@thm:eccr-rho-bound). Từ chương về đẳng giống bạn cần [[isogeny|đẳng giống]], công thức Vélu (@thm:isog-velu), [[weil-pairing|cặp ghép Weil]] (@def:isog-weil-pairing, @thm:isog-weil-properties) và thuật toán Miller (@alg:isog-miller). Mục 7.8 dùng số lớp của @def:cmul-class-number. Từ A5 bạn cần [[finite-field|trường hữu hạn]] (@thm:ffld-existence). Từ tập này bạn cần các bài toán Diffie-Hellman của Chương 6 (@def:dlgc-cdh, @def:dlgc-ddh), mã hóa khóa công khai của Chương 5 và tiên tri ngẫu nhiên của Chương 4 (@def:hmsg-random-oracle). Các điểm của một đường cong được viết bằng phép cộng, như trong T4: $kP$ là bội thứ $k$ của $P$, và $O$ là điểm ở vô cực.
