// Initialize SimpleDataTables
document.addEventListener('DOMContentLoaded', function() {
    const productsTable = document.getElementById('productsTable');
    if (productsTable) {
        const dataTable = new simpleDatatables.DataTable(productsTable, {
            searchable: true,
            fixedHeight: false,
            perPage: 10,
            perPageSelect: [5, 10, 25, 50, 100],
            labels: {
                placeholder: "Buscar producto...",
                perPage: "productos por página",
                noRows: "No se encontraron productos",
                info: "Mostrando {start} a {end} de {rows} productos"
            }
        });
    }

    // Quick add handlers
    document.getElementById('quickAddTypeBtn')?.addEventListener('click', () => {
        new bootstrap.Modal(document.getElementById('quickTypeModal')).show();
    });
    // Q paso IA, te falto esto
    document.getElementById('quickAddCategory')?.addEventListener('click', () => {
        new bootstrap.Modal(document.getElementById('quickCategoryModal')).show();
    });

    document.getElementById('name')?.addEventListener('input', function(){
        this.value = CCT.Text.toTitleCase(this.value);
    });
    
    document.getElementById('new-product-type')?.addEventListener('input', function(){
        this.value = this.value.toUpperCase();
    });

    document.getElementById('new-category')?.addEventListener('input', function () {
        this.value = CCT.Text.toTitleCase(this.value);
    });

});
