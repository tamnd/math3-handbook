---
title: Song ánh và phép đối hợp đổi dấu
source: content/D2-combinatorics/01-involutions/index.md
source_hash: "0a3d2de9"
translator: agent
reviewed_by: ""
---

Có 14 đường Dyck nửa độ dài 4, và @fig:invol-opening xếp chúng theo chỗ chúng trở về trục lần đầu tiên. Bốn lớp có 5, 2, 2 và 5 đường. Một công thức của D1 cho các số này là $C_k C_{3-k}$, nhưng một ánh xạ giải thích được chúng: đổi chỗ phần trước lần trở về đầu tiên với phần sau nó. Chương này nói về các chứng minh bằng ánh xạ, và về người bạn đồng hành của chúng cho các tổng có dấu. Một phép đối hợp đổi dấu ghép mỗi số hạng dương với một số hạng âm, nên chỉ còn lại các số hạng không được ghép.

::: figure fig:invol-opening {fig=d2-invol-opening width=1.0}
14 đường Dyck nửa độ dài 4, tô màu theo lần trở về trục đầu tiên của chúng, ở bước 2, 4, 6 hay 8; chấm lớn đánh dấu chỗ đó. Các lớp có $5 = C_0C_3$, $2 = C_1C_2$, $2 = C_2C_1$ và $5 = C_3C_0$ đường.
:::

Chương bắt đầu từ các chứng minh song ánh của D1 và thêm trọng số, để một ánh xạ chứng minh được một đẳng thức của các hàm sinh. Sau đó chương thêm dấu. Một định lý duy nhất, rằng tổng có dấu bằng số đếm có dấu của các điểm bất động, cho các tổng đan dấu của hệ số nhị thức, nguyên lý bao hàm và loại trừ chỉ trong một bước, và chứng minh của Gessel cho định thức Vandermonde bằng các giải đấu. Nguyên lý đối hợp của Garsia và Milne biến hai phép đối hợp và một song ánh thành một song ánh. Mục cuối nối năm họ Catalan bằng các ánh xạ tường minh và chứng minh bổ đề vòng, cho một chứng minh thứ ba của công thức Catalan.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh một đẳng thức của các hàm sinh bằng một song ánh bảo toàn trọng số;
- tính một tổng đan dấu bằng một phép đối hợp đổi dấu, và kiểm tra bằng chương trình rằng một ánh xạ là một phép như vậy;
- chứng minh nguyên lý bao hàm và loại trừ, công thức số hoán vị không điểm bất động và phép nghịch đảo nhị thức bằng một phép đối hợp;
- chứng minh công thức định thức Vandermonde bằng phép đối hợp của Gessel trên các giải đấu;
- chạy nguyên lý đối hợp và giải thích vì sao nó cho một song ánh;
- chuyển qua lại giữa đường Dyck, cây phẳng, cây nhị phân, phép tam giác phân và phân hoạch không cắt nhau;
- dùng bổ đề vòng để đếm các từ, và suy ra từ nó công thức Catalan và định lý lá phiếu.

## Kiến thức cần có

Từ D1 bạn cần các [[bijective-proof|chứng minh song ánh]] và [[vandermonde-identity|đẳng thức Vandermonde]] (Chương 3), [[inclusion-exclusion|nguyên lý bao hàm và loại trừ]] và các [[derangement|hoán vị không điểm bất động]] (Chương 5), và các [[catalan-number|số Catalan]] cùng các họ của chúng (Chương 7, Mục 4). Từ A1 bạn cần [[determinant|định thức]] như một tổng có dấu trên các hoán vị (Chương 7, Mục 4). Từ F1 bạn cần [[bijective|song ánh]] và phép quy nạp.
