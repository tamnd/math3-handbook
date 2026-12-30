---
title: "Đường cong Peano và định lý bất biến miền"
source: content/G27-dimension-and-continua/01-peano-curves/index.md
source_hash: "ec086f1d"
translator: agent
reviewed_by: ""
---

Năm 1890 Peano dựng một ánh xạ liên tục từ đoạn $I = [0, 1]$ lên hình vuông $I^2$. Hình vuông được cắt thành chín hình vuông, rồi thành $81$ hình vuông, và đường cong đi qua chúng theo một thứ tự trong đó mỗi hình vuông có chung một cạnh với hình vuông kế tiếp (@fig:pean-opening). Giới hạn của các đường gấp khúc này đi qua mọi điểm của hình vuông.

::: figure fig:pean-opening {fig=g27-pean-opening width=0.95}
Ba đường gấp khúc đầu tiên của đường cong Peano. Mỗi đường gấp khúc nối tâm của các hình vuông cạnh $3^{-n}$ theo thứ tự của đường cong, với $n = 1, 2, 3$. Hai hình vuông liên tiếp có chung một cạnh, nên mỗi bước của đường gấp khúc có độ dài $3^{-n}$.
:::

Vậy một đường cong có thể lấp đầy một hình vuông, và số tọa độ không phải là một bất biến tôpô của không gian theo nghĩa ngây thơ. Chương này hỏi những không gian nào là ảnh liên tục của $I$, và tìm ra câu trả lời của Hahn và Mazurkiewicz: đó là các không gian mêtric compact, liên thông, liên thông địa phương. Trên đường đi, chương chỉ ra rằng mọi không gian mêtric compact là một ảnh của tập Cantor. Sau đó chương chứng minh bổ đề Sperner, một sự kiện đếm về các tam giác được gán nhãn, và từ bổ đề này suy ra định lý điểm bất động Brouwer và định lý bất biến miền mà không cần đồng điều.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa đường cong Hilbert là điểm bất động của một ánh xạ co, chứng minh rằng nó là toàn ánh và Hölder với số mũ $\tfrac12$, và tính các giá trị của nó;
- ánh xạ tập Cantor lên một không gian mêtric compact khác rỗng bất kỳ, qua một phép co rút từ tập Cantor lên một tập con đóng;
- chứng minh rằng một continuum Peano liên thông cung, và rằng một không gian Hausdorff là một ảnh liên tục của $I$ khi và chỉ khi nó là một continuum Peano;
- đếm các đơn hình đủ nhãn bằng các cửa, và suy ra bổ đề KKM và định lý điểm bất động Brouwer từ bổ đề Sperner;
- chứng minh định lý bất biến miền từ định lý Brouwer và định lý mở rộng Tietze;
- chạy gói Go `curves` để kiểm tra các cận cho đường cong Hilbert và đường cong Peano, và tính chẵn lẻ trong bổ đề Sperner.

## Kiến thức cần có

Từ N3, bạn cần [[cantor-set|tập Cantor]] và các chữ số tam phân của nó (@def:cpt-cantor-set, @prop:cpt-cantor-digits), [[lebesgue-number|số Lebesgue]] (@thm:cpt-lebesgue-number) và [[epsilon-chain|ε-xích]] (@prop:mcon-epsilon-chain). Bạn cũng cần các điểm cắt (@prop:mcon-cut-points), [[topologists-sine-curve|đường cong sin của nhà tôpô]] (@prop:mcon-sine-curve) và định lý điểm bất động Banach (@thm:cmap-banach). Các chứng minh dùng giới hạn đều (@thm:nsp-uniform-limit, @thm:nsp-ck-banach) và phép xấp xỉ các hàm liên tục bằng các hàm Lipschitz (@ex:sw-lipschitz). Từ G1, bạn cần các không gian Hausdorff compact (@thm:tcpt-homeomorphism, @thm:sax-compact-normal), [[locally-connected|tính liên thông địa phương]] (@def:tcon-locally-connected, @thm:tcon-open-path-connected) và các ánh xạ thương (@prop:spq-closed-surjection). Bạn cũng cần định lý mở rộng Tietze (@thm:ury-tietze) và định lý mêtric hóa Urysohn (@thm:metz-urysohn). Từ G5, bạn cần các đơn hình và phép chia trọng tâm của chúng (@def:exc-subdivision, @lem:exc-diameter), và để so sánh, định lý Brouwer và định lý bất biến miền được chứng minh bằng đồng điều (@cor:exc-brouwer, @thm:exc-invariance-domain). Từ F3, bạn cần [[zorn-lemma|bổ đề Zorn]].
